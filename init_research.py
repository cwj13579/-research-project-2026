import os

# 研究信息（把这里改成你自己的！）
PROJECT_NAME = "Digital_Tools_Research"
ORCID_ID = "https://orcid.org/你的ORCID号码"

def initialize_ecosystem():
    # 自动建文件夹
    directories = ['data/raw', 'data/processed', 'scripts', 'bib', 'docs']
    for folder in directories:
        os.makedirs(folder, exist_ok=True)
        print(f"Created: {folder}")

    # 自动生成 README.md
    readme_content = f"""# {PROJECT_NAME}
## Researcher Information
- **ORCID:** {ORCID_ID}

## Project Structure
- `data/`: 原始数据与处理后数据
- `scripts/`: 自动化脚本
- `bib/`: 参考文献文件
- `docs/`: 文档与草稿

*自动生成 by init_research.py*
"""
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme_content)
    print("Success：项目结构与README已生成")

if __name__ == "__main__":
    initialize_ecosystem()