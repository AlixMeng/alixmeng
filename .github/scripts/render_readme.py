import re
from pathlib import Path

THEMES = [
    {
        "name": "Tokyo Night",
        "banner_color": "0:1a1b27,50:7aa2f7,100:bb9af7",
        "banner_font_color": "ffffff",
        "typing_color": "7AA2F7",
        "stats_theme": "tokyonight",
        "graph_theme": "tokyo-night",
        "badge_color": "7aa2f7",
    },
    {
        "name": "Synthwave Radical",
        "banner_color": "0:141321,50:fe428e,100:f8d847",
        "banner_font_color": "ffffff",
        "typing_color": "FE428E",
        "stats_theme": "radical",
        "graph_theme": "react-dark",
        "badge_color": "fe428e",
    },
    {
        "name": "Dracula Midnight",
        "banner_color": "0:282a36,50:bd93f9,100:ff79c6",
        "banner_font_color": "f8f8f2",
        "typing_color": "BD93F9",
        "stats_theme": "dracula",
        "graph_theme": "dracula",
        "badge_color": "bd93f9",
    },
    {
        "name": "Nord Aurora",
        "banner_color": "0:2e3440,50:88c0d0,100:81a1c1",
        "banner_font_color": "eceff4",
        "typing_color": "88C0D0",
        "stats_theme": "nord",
        "graph_theme": "nord",
        "badge_color": "88c0d0",
    },
]


def render(theme_idx: int) -> str:
    t = THEMES[theme_idx % len(THEMES)]
    theme_slug = t["name"].replace(" ", "%20")
    return f"""<!-- THEME_INDEX:{theme_idx % len(THEMES)} -->
<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color={t['banner_color']}&height=200&section=header&text=Alix%20Meng&fontSize=52&fontColor={t['banner_font_color']}&animation=fadeIn&fontAlignY=38&desc=Full-Stack%20Builder%20%C2%B7%20AI%20%26%20Automation%20%C2%B7%20Lab%20Informatics&descAlignY=60&descSize=16" alt="Alix Meng Banner" />

<a href="https://github.com/AlixMeng">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=3200&pause=1000&color={t['typing_color']}&center=true&vCenter=true&width=620&lines=Building+AI+Agents+%26+Automation+Workflows;Python+%7C+C%23+%7C+Go+%7C+TypeScript+%7C+Docker;Always+exploring+useful+open-source+tools" alt="Typing SVG" />
</a>

<br/>

[![GitHub](https://img.shields.io/badge/GitHub-AlixMeng-181717?style=flat-square&logo=github)](https://github.com/AlixMeng)
[![Website](https://img.shields.io/badge/Blog-alixmeng.github.io-0A66C2?style=flat-square&logo=google-chrome&logoColor=white)](https://alixmeng.github.io)
[![Theme](https://img.shields.io/badge/Theme-{theme_slug}-{t['badge_color']}?style=flat-square)](#)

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
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/C%23-239120?style=for-the-badge&logo=csharp&logoColor=white" alt="C#" />
  <img src="https://img.shields.io/badge/Go-00ADD8?style=for-the-badge&logo=go&logoColor=white" alt="Go" />
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white" alt="TypeScript" />
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript" />
  <img src="https://img.shields.io/badge/C%2B%2B-00599C?style=for-the-badge&logo=cplusplus&logoColor=white" alt="C++" />
  <img src="https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker" />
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
  <img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color={t['banner_color']}&height=90&section=footer" alt="Footer" />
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
