import os

base_url = "https://s125371.xyz.ci"  # Update with your actual URL
urls = []

for root, _, files in os.walk("."):
  if "/." in root or "\\." in root:
    continue
  for file in sorted(files):
    if file.endswith(".html"):
      # Clean up the relative path
      path = os.path.join(root, file).replace("\\", "/")
      if path.startswith("./"):
        path = path[2:]
      urls.append(f"  <url>\n    <loc>{base_url}/{path}</loc>\n  </url>")

sitemap = (
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://sitemaps.org">\n'
    + "\n".join(urls)
    + "\n</urlset>\n"
)

with open("sitemap.xml", "w", encoding="utf-8") as f:
  f.write(sitemap)
