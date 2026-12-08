#import "@preview/fletcher:0.6.0": diagram, edge, node

#let method-flow(palette) = {
  let stage(title, detail) = block(width: 139pt, height: 44pt)[
    #text(palette.ink, weight: "bold", size: 14pt, title)
    #v(4pt, weak: true)
    #text(palette.secondary, size: 11pt, detail)
  ]

  let chip(label) = block(
    width: 100%,
    fill: palette.chip,
    stroke: 0.6pt + palette.chip-border,
    radius: 4pt,
    inset: (x: 6pt, y: 5pt),
    align(center, text(palette.secondary, weight: "medium", size: 11pt, label)),
  )

  block(
    width: 392pt,
    fill: palette.panel,
    stroke: 0.7pt + palette.border,
    radius: 14pt,
    inset: 17pt,
    [
      #align(center, diagram(
        spacing: (28pt, 20pt),
        node-fill: palette.node,
        node-stroke: 0.8pt + palette.node-border,
        node-inset: 10pt,
        node-corner-radius: 7pt,
        edge-stroke: 1.4pt + palette.accent,
        node((0, 0), stage([Strategic Use Case], [Client 360, Risk, Compliance])),
        node((1, 0), stage([Use Case Tree], [Scope and sequence])),
        node((1, 1), stage([Semantic Packages], [Reusable business capabilities]),
          fill: palette.focus, stroke: palette.focus-border),
        node((0, 1), stage([Running EKG], [Measured, governed, improved])),
        edge((0, 0), (1, 0), "-|>"),
        edge((1, 0), (1, 1), "-|>"),
        edge((1, 1), (0, 1), "-|>"),
      ))
      #v(11pt)
      #line(length: 100%, stroke: 0.7pt + palette.divider)
      #v(7pt)
      #text(palette.ink, weight: "bold", size: 12pt)[Semantic package contents]
      #v(6pt)
      #grid(
        columns: (1fr, 1fr, 1fr),
        gutter: 5pt,
        ..("Outcomes", "Stories", "Workflows", "Data Products", "Ontologies", "Tests").map(chip),
      )
    ],
  )
}
