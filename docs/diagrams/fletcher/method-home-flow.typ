#import "@preview/fletcher:0.6.0": diagram, edge, node

#set page(width: auto, height: auto, margin: 5pt)
#set text(font: "Roboto", size: 10pt)
#let dark = sys.inputs.at("scheme", default: "light") == "dark"
#let ink = if dark { rgb("#edf1ff") } else { rgb("#172345") }
#let detail = if dark { rgb("#ccd6ee") } else { rgb("#39496c") }
#let outline = if dark { rgb("#7785a9") } else { rgb("#8c9abe") }
#let fills = if dark {
  ("#283657", "#233c4d", "#313853", "#293e3b")
} else {
  ("#edf1ff", "#e9f5f8", "#f0eefb", "#e9f5ee")
}

#let stage(position, name, title, subtitle, fill) = node(
  position,
  align(left, stack(dir: ttb, spacing: 5pt,
    text(ink, weight: "bold", size: 12pt, title),
    text(detail, subtitle),
  )),
  name: name,
  width: 127pt,
  height: 46pt,
  inset: 9pt,
  corner-radius: 7pt,
  fill: rgb(fill),
  stroke: 0.7pt + outline,
)

#diagram(
  spacing: 36pt,
  edge-stroke: 1.2pt + outline,
  stage((0, 0), <strategy>, "Strategic Use Case", "Client 360, Risk, Compliance", fills.at(0)),
  stage((1, 0), <tree>, "Use Case Tree", "Scope and sequence", fills.at(1)),
  stage((2, 0), <packages>, "Semantic Packages", "Reusable business capabilities", fills.at(2)),
  stage((3, 0), <running>, "Running EKG", "Measured, governed, improved", fills.at(3)),
  edge(<strategy>, <tree>, "-|>"),
  edge(<tree>, <packages>, "-|>"),
  edge(<packages>, <running>, "-|>"),
)
