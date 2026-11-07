# GraphArch review pilot

This parallel publication uses authored Markdown, `.pages.yaml`
navigation, and PlantUML sources. The existing MkDocs deployment
remains unchanged. Install the local `plantuml` executable before
building; the configured documentor retains its outputs and source
provenance in the graph.

```sh
grapharch publication build-site --source . \
  --definitions grapharch-pilot.ttl --project urn:method \
  --target urn:method:site --output-root .grapharch-preview
python3 -m http.server 8850 --directory .grapharch-preview
```

Open <http://localhost:8850/method/> and compare with
<https://method.ekgf.org/>. The home page uses canonical Markdown and
source-owned presentation hints, with the shared EKGF theme. It does
not maintain a separate copy of its prose for the website. Production
cutover waits for content, links, navigation, diagrams, search, and
responsive verification.

The legacy `docs/robots.txt` targets the production Method domain. It
is excluded from the parallel preview. GraphArch owns the generated
robots and sitemap artifacts; production crawl directives still
require review before a deployment cutover.
