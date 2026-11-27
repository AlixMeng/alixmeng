import re
from pathlib import Path

THEMES = [
    {
        "name": "Tokyo Night",
        "accent": "7AA2F7",
        "accent_hex": "7aa2f7",
        "secondary_hex": "bb9af7",
        "bg_hex": "1a1b27",
        "banner_color": "0:1a1b27,50:7aa2f7,100:bb9af7",
        "stats_theme": "tokyonight",
        "graph_theme": "tokyo-night",
    },
    {
        "name": "Synthwave Radical",
        "accent": "FE428E",
        "accent_hex": "fe428e",
        "secondary_hex": "f8d847",
        "bg_hex": "141321",
        "banner_color": "0:141321,50:fe428e,100:f8d847",
        "stats_theme": "radical",
        "graph_theme": "react-dark",
    },
    {
        "name": "Dracula Midnight",
        "accent": "BD93F9",
        "accent_hex": "bd93f9",
        "secondary_hex": "ff79c6",
        "bg_hex": "282a36",
        "banner_color": "0:282a36,50:bd93f9,100:ff79c6",
        "stats_theme": "dracula",
        "graph_theme": "dracula",
    },
    {
        "name": "Nord Aurora",
        "accent": "88C0D0",
        "accent_hex": "88c0d0",
        "secondary_hex": "81a1c1",
        "bg_hex": "2e3440",
        "banner_color": "0:2e3440,50:88c0d0,100:81a1c1",
        "stats_theme": "nord",
        "graph_theme": "nord",
    },
]


def render(theme_idx: int) -> str:
    t = THEMES[theme_idx % len(THEMES)]
    theme_slug = t["name"].replace(" ", "%20")
    return f"""<!-- THEME_INDEX:{theme_idx % len(THEMES)} -->
<div align="center">

<img width="100%" src="./assets/banner.jpg" alt="Alix Meng Banner" />

<br/><br/>

<a href="https://github.com/AlixMeng">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=3200&pause=1000&color={t['accent']}&center=true&vCenter=true&width=640&lines=Full-Stack+Builder+%C2%B7+AI+%26+Automation+Workflows;Python+%7C+C%23+%7C+Go+%7C+TypeScript+%7C+Docker;Laboratory+Informatics+%26+Open-Source+Explorer" alt="Typing SVG" />
</a>

<br/>

[![GitHub](https://img.shields.io/badge/GitHub-AlixMeng-{t['bg_hex']}?style=for-the-badge&logo=github&logoColor={t['accent_hex']})](https://github.com/AlixMeng)
[![Website](https://img.shields.io/badge/Blog-alixmeng.github.io-{t['accent_hex']}?style=for-the-badge&logo=google-chrome&logoColor=white)](https://alixmeng.github.io)
[![Theme](https://img.shields.io/badge/Theme-{theme_slug}-{t['secondary_hex']}?style=for-the-badge)](#)

</div>

---

### 🧑‍💻 About Me

- 🛠️ **Building**: AI-assisted workflows, desktop & web utilities, and full-stack business apps
- 🧪 **Background**: Laboratory Information Management Systems (LIMS) & instrument data automation
- 🌱 **Exploring**: LLM Agents, MCP, media processing pipelines, and self-hosted infrastructure
- 🗂️ **Workspace**: [`AlixMeng-Forks`](https://github.com/AlixMeng-Forks) (Tracked Forks) · [`AlixMeng-focus`](https://github.com/AlixMeng-focus) (Active Workflows) · [`AlixMeng-Archive`](https://github.com/AlixMeng-Archive) (Archived)

---

### 🧰 Tech Stack

<p align="center">
  <img src="https://img.shields.io/badge/Python-{t['bg_hex']}?style=for-the-badge&logo=python&logoColor={t['accent_hex']}" alt="Python" />
  <img src="https://img.shields.io/badge/C%23-{t['bg_hex']}?style=for-the-badge&logo=csharp&logoColor={t['accent_hex']}" alt="C#" />
  <img src="https://img.shields.io/badge/Go-{t['bg_hex']}?style=for-the-badge&logo=go&logoColor={t['accent_hex']}" alt="Go" />
  <img src="https://img.shields.io/badge/TypeScript-{t['bg_hex']}?style=for-the-badge&logo=typescript&logoColor={t['accent_hex']}" alt="TypeScript" />
  <img src="https://img.shields.io/badge/JavaScript-{t['bg_hex']}?style=for-the-badge&logo=javascript&logoColor={t['accent_hex']}" alt="JavaScript" />
  <img src="https://img.shields.io/badge/C%2B%2B-{t['bg_hex']}?style=for-the-badge&logo=cplusplus&logoColor={t['accent_hex']}" alt="C++" />
  <img src="https://img.shields.io/badge/Docker-{t['bg_hex']}?style=for-the-badge&logo=docker&logoColor={t['accent_hex']}" alt="Docker" />
</p>

---

### 📌 Featured Projects

| Project | Description | Stack |
| :--- | :--- | :--- |
| [**srt-splitter-app**](https://github.com/AlixMeng/srt-splitter-app) | 基于 HanLP 的 Web 应用，用于修正 Whisper 生成的长字幕切分 | Python |
| [**chroma-sort**](https://github.com/AlixMeng/chroma-sort) | Functions to sort HPLC (Agilent) and UPLC (Waters) data | Python |
| [**alixmeng.github.io**](https://github.com/AlixMeng/alixmeng.github.io) | Personal website & technical notes | JavaScript |
| [**Molecula**](https://github.com/AlixMeng-Archive/Molecula) | A fully customizable LIMS (Archived) | C# |

---

### 📊 GitHub Analytics

<div align="center">
  <img height="165" src="https://github-readme-stats.vercel.app/api?username=AlixMeng&show_icons=true&theme={t['stats_theme']}&hide_border=true" alt="AlixMeng's GitHub stats" />
  <img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=AlixMeng&layout=compact&theme={t['stats_theme']}&hide_border=true" alt="Top Languages" />
</div>

<div align="center">
  <img src="https://streak-stats.demolab.com?user=AlixMeng&theme={t['stats_theme']}&hide_border=true" alt="GitHub Streak" />
</div>

<div align="center">
  <img width="95%" src="https://github-readme-activity-graph.vercel.app/graph?username=AlixMeng&theme={t['graph_theme']}&hide_border=true" alt="Activity Graph" />
</div>

<div align="center">
  <img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color={t['banner_color']}&height=85&section=footer" alt="Footer" />
</div>
"""


def main():
    readme_path = Path("README.md")
    next_idx = 0
    if readme_path.exists():
        content = readme_path.read_text(encoding="utf-8")
        m = re.search(r"<!-- THEME_INDEX:(\d+) -->", content)
        if m:
            next_idx = (int(m.group(1)) + 1) % len(THEMES)
    readme_path.write_text(render(next_idx), encoding="utf-8")
    print(f"Rendered README.md with theme #{next_idx}: {THEMES[next_idx]['name']}")


if __name__ == "__main__":
    main()
