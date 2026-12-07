// Recreate the SVG variants with Typst 0.15.1 and Roboto installed:
// typst compile process-flow.typ process-flow.svg
// typst compile process-flow-dark.typ process-flow_dark.svg

#import "@preview/fletcher:0.6.0": diagram, edge, node

#let process-flow(palette) = {
  let plan = 119pt
  let build = 367pt
  let run = 615pt
  let pos(x, y) = (x, -y)

  let stage(x, y, name, title, details: ()) = node(
    pos(x, y),
    align(left, stack(
      dir: ttb,
      spacing: 4pt,
      text(palette.ink, size: 15pt, weight: "bold", title),
      ..if details.len() > 0 {
        (stack(
          dir: ttb,
          spacing: 2pt,
          ..details.map(detail => text(palette.secondary, size: 10.4pt, detail)),
        ),)
      } else { () },
    )),
    name: name,
    width: 176pt,
    inset: 9pt,
    fill: palette.node,
    stroke: 0.7pt + palette.border,
    corner-radius: 7pt,
  )

  let phase(x, number, title, tone, fill, name) = (
    node(pos(x, 270pt), width: 206pt, height: 490pt, inset: 0pt,
      fill: fill, stroke: 0.7pt + palette.border, corner-radius: 12pt, layer: -2),
    node(pos(x, 49pt), [
      #text(tone, size: 11pt, weight: "bold", number)
      #h(7pt)
      #text(palette.ink, size: 19pt, weight: "bold", title)
    ], name: name, fill: none, stroke: none, inset: 3pt),
  )

  diagram(
    spacing: 0pt,
    edge-stroke: 1.35pt + palette.flow,
    edge-corner-radius: 7pt,
    ..phase(plan, "01", "Plan", palette.plan, palette.plan-panel, <plan>),
    ..phase(build, "02", "Build", palette.build, palette.build-panel, <build>),
    ..phase(run, "03", "Run", palette.run, palette.run-panel, <run>),
    node(pos(plan, 86pt), name: <start>, width: 8pt, height: 8pt, inset: 0pt,
      fill: palette.plan, stroke: none, shape: "ellipse"),
    stage(plan, 145pt, <envision>, "Envision", details: (
      "A shared strategy", "EKG envisioning", "EKG as a business enabler",
    )),
    stage(plan, 243pt, <discover>, "Discover", details: (
      "Strategic use cases", "Initial use case tree", "Business knowledge",
      "Priorities and outcomes",
    )),
    stage(plan, 349pt, <assess>, "Assess", details: (
      "Current state", "Required next state", "Business, organization, data",
      "and technology maturity", "Scalability assessment",
    )),
    stage(plan, 462pt, <chart>, "Chart", details: (
      "Viable roadmap", "Business case", "Stakeholder agreement", "Mandate",
    )),
    stage(build, 462pt, <allocate>, "Allocate", details: ("Budget and team",)),
    stage(build, 381pt, <implement>, "Implement", details: ("Detail the use case",)),
    stage(build, 305pt, <test>, "Test", details: ("Add test scenarios", "Full coverage")),
    stage(build, 227pt, <verify>, "Verify", details: ("Verify with business",)),
    stage(build, 145pt, <deliver>, "Deliver", details: (
      "Continuously improve", "Deliver small increments", "Deliver frequently",
    )),
    stage(run, 145pt, <deploy>, "Deploy", details: (
      "Infrastructure as code", "Continuous deployment", "Fully automated",
    )),
    stage(run, 242pt, <operate>, "Operate"),
    stage(run, 344pt, <measure>, "Measure", details: (
      "Performance", "Availability", "Vulnerability", "Business outcomes",
    )),
    stage(run, 462pt, <optimize>, "Optimize", details: (
      "Structural feedback loop", "Continuously improve",
      "Continuously update", "the use case tree",
    )),
    edge(<start>, <envision>, "-|>"),
    edge(<envision>, <discover>, "-|>"),
    edge(<discover>, <assess>, "-|>"),
    edge(<assess>, <chart>, "-|>"),
    edge(<chart>, <allocate>, "-|>",
      stroke: 1.7pt + palette.transition),
    node(pos(243pt, 427pt),
      align(center, text(palette.transition, size: 9pt, weight: "bold")[Handover\ to delivery\ manager]),
      fill: palette.paper, stroke: none, inset: 2pt),
    edge(<allocate>, <implement>, "-|>"),
    edge(<implement>, <test>, "-|>"),
    edge(<test>, <verify>, "-|>"),
    edge(<verify>, <deliver>, "-|>"),
    edge(<deliver>, <deploy>, "-|>", stroke: 1.7pt + palette.transition),
    edge(<deploy>, <operate>, "-|>"),
    edge(<operate>, <measure>, "-|>"),
    edge(<measure>, <optimize>, "-|>"),
    edge(<optimize>, pos(run, 554pt), pos(-4pt, 554pt), pos(-4pt, 49pt), <plan>, "-|>",
      stroke: (paint: palette.feedback, thickness: 1.3pt, dash: "dashed")),
    node(pos(367pt, 554pt),
      text(palette.feedback, size: 10pt, weight: "bold")[Structural feedback to Plan],
      fill: palette.paper, stroke: none, inset: 5pt),
  )
}
