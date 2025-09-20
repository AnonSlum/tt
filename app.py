import sys
import os
import markdown2
import requests

def convert_md_to_html(md_file, output_file=None):
    # Read markdown file
    with open(md_file, "r", encoding="utf-8") as f:
        md_content = f.read()

    # Convert Markdown → HTML with extras
    html_content = markdown2.markdown(
        md_content,
        extras=["fenced-code-blocks", "tables", "strike", "task_list"]
    )

    # Get GitHub Markdown CSS
    css_url = "https://cdnjs.cloudflare.com/ajax/libs/github-markdown-css/5.5.0/github-markdown.min.css"
    css = requests.get(css_url).text

    # highlight.js (GitHub theme)
    highlight_css = "https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/styles/github.min.css"
    highlight_js = "https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/highlight.min.js"

    # Wrap HTML
    html_template = f"""
    <!DOCTYPE html>
    <html>
    <head>
      <meta charset="utf-8">
      <title>{os.path.basename(md_file)}</title>
      <style>
        body {{
          box-sizing: border-box;
          min-width: 200px;
          max-width: 980px;
          margin: 0 auto;
          padding: 45px;
        }}
        {css}
      </style>
      <link rel="stylesheet" href="{highlight_css}">
    </head>
    <body>
      <article class="markdown-body">
        {html_content}
      </article>
      <script src="{highlight_js}"></script>
      <script>hljs.highlightAll();</script>
    </body>
    </html>
    """

    # Decide output filename
    if not output_file:
        output_file = os.path.splitext(md_file)[0] + ".html"

    # Write to file
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(html_template)

    print(f"✅ Converted {md_file} → {output_file}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python md_to_html.py <file.md> [output.html]")
        sys.exit(1)

    md_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None

    convert_md_to_html(md_file, output_file)
