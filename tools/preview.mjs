// Run on trusted, local Markdown. See CONTRIBUTING.md for the dependency versions.
import fs from "node:fs"
import path from "node:path"
import MarkdownIt from "markdown-it"
import extension from "@vscode/markdown-it-katex"
import {unified} from "unified"
import parse from "remark-parse"
import gfm from "remark-gfm"
import math from "remark-math"
import {init} from "mathjax"

const engine = await init({
  loader: {load: ["input/tex", "output/svg"]},
  tex: {packages: {"[-]": ["noerrors", "noundefined", "require", "autoload"]}}
})
const githubStyle = unified().use(parse).use(gfm).use(math)
const counters = {files: 0, inline: 0, display: 0, errors: 0, wide: 0}

function* files(name) {
  if (fs.statSync(name).isFile()) {
    if (name.endsWith(".md")) yield name
    return
  }
  for (const item of fs.readdirSync(name, {withFileTypes: true})) {
    if (item.isSymbolicLink() || item.name.startsWith(".") || ["node_modules", "build"].includes(item.name)) continue
    yield* files(path.join(name, item.name))
  }
}

function* mathNodes(node) {
  if (node.type === "inlineMath" || node.type === "math") yield node
  for (const child of node.children || []) yield* mathNodes(child)
}

function expected(text) {
  const expressions = []
  let block = null
  let code = false
  for (const [number, line] of text.split(/\r?\n/).entries()) {
    if (line.startsWith("```")) code = !code
    if (code) continue
    if (line === "$$") {
      if (block) {
        expressions.push({content: block.lines.join("\n"), display: true, line: block.line})
        block = null
      } else {
        block = {lines: [], line: number + 1}
      }
    } else if (block) {
      block.lines.push(line)
    } else {
      for (const hit of line.replace(/`[^`]*`/g, "").matchAll(/\$([^$]+)\$/g)) {
        expressions.push({content: hit[1], display: false, line: number + 1})
      }
    }
  }
  return expressions
}

// GitHub can recognize emphasis or links before extracting the inline formulas.
// A math-aware parser alone misses this failure. Check the unextended tokens too.
const ordinary = new MarkdownIt({html: true, linkify: true})
function checkMarkdown(source, error) {
  for (const block of ordinary.parse(source, {})) {
    if (block.type !== "inline" || !block.content.includes("$") || block.content.includes("$$")) continue
    const remaining = block.children.filter(t => t.type === "text").map(t => t.content).join("\n")
    for (const [formula] of block.content.replace(/`[^`]*?`/g, "").matchAll(/\$[^$\n]+\$/g)) {
      if (!remaining.includes(formula)) {
        error((block.map?.[0] ?? 0) + 1, "Ordinary Markdown changes " + formula)
      }
    }
  }
}

async function inspect(file) {
  const source = fs.readFileSync(file, "utf8")
  counters.files++
  const error = (line, detail) => {
    console.error(file + ":" + line, detail)
    counters.errors++
  }
  checkMarkdown(source, error)
  const all = expected(source)
  const md = new MarkdownIt({html: true}).use(extension.default, {
    enableFencedBlocks: true, globalGroup: true, macros: {}
  })
  const it = md.parse(source, {}).flatMap(t => [t, ...(t.children || [])])
    .filter(t => ["math_inline", "math_block"].includes(t.type))
    .map(t => ({content: t.content.trimEnd(), display: t.type === "math_block"}))
  const gh = [...mathNodes(githubStyle.parse(source))]
    .map(t => ({content: t.value, display: t.type === "math"}))
  for (const [label, parsed] of [["VS Code plugin", it], ["GFM with remark-math", gh]]) {
    if (parsed.length !== all.length) {
      error(1, label + " parsed " + parsed.length + " of " + all.length + " formulas")
    }
    const i = all.findIndex((t, n) => t.content !== parsed[n]?.content || t.display !== parsed[n]?.display)
    if (i >= 0) error(all[i].line, label + " first discrepancy at " + all[i].content)
  }
  const html = md.render(source)
  const errors = [...html.matchAll(/class="katex-error".*?title="([^"]*)"/gs)]
  for (const hit of errors) error(1, "KaTeX rejected " + hit[1])
  const count = (html.match(/class="katex"/g) || []).length
  if (count !== all.length) error(1, "KaTeX rendered " + count + " of " + all.length + " formulas")
  for (const {content, display, line} of all) {
    counters[display ? "display" : "inline"]++
    try {
      const node = await engine.tex2svgPromise(content, {display})
      const svg = engine.startup.adaptor.outerHTML(node)
      if (svg.includes('data-mml-node="merror"')) {
        error(line, "MathJax rejected " + content)
      }
      const width = Number(svg.match(/<svg[^>]* width="([\d.]+)ex"/)?.[1])
      if (width > (display ? 84 : 62)) {
        console.warn(file + ":" + line, "Review width", Math.ceil(width) + "ex", content.slice(0, 65))
        counters.wide++
      }
    } catch (e) {
      error(line, e.message)
    }
  }
}

for (const root of process.argv.slice(2)) {
  for (const file of files(root)) await inspect(file)
}
console.log(counters)
if (!counters.files || counters.errors) process.exitCode = 1
