# AIRP 角色补丁库

适用于 Amiastartou/airp-patches。网站以角色姓名作为补丁索引，支持搜索、展开阅读和一键复制。

## 首次部署

1. 解压部署包。进入解压后的文件夹（不要把外层文件夹或 ZIP 本身上传）。
2. 打开你的仓库 https://github.com/Amiastartou/airp-patches 。
3. 点击空仓库中的 uploading an existing file，把 `template.html`、`build.py`、`README.md`、`patches` 文件夹和 `.github` 文件夹一起拖进去。确认路径包含 `.github/workflows/deploy.yml` 和 `patches/示例角色.txt`，然后 Commit changes 到 main。
   - 若网页未上传 .github 文件夹，请点击 Add file → Create new file，将文件名设为 `.github/workflows/deploy.yml`，粘贴部署包中同名文件的全部内容并提交。
4. 在仓库上方点击 Settings → Pages → Build and deployment → Source，选择 GitHub Actions（不是 Deploy from a branch）。
5. 点击仓库上方 Actions → Deploy AIRP patch library → Run workflow（main），等待成功。
6. 访问 https://amiastartou.github.io/airp-patches/ 。

如果初次上传时部署任务失败（尚未启用 Pages），完成第 4 步后重新运行即可。

## 添加、更新、删除补丁

- 每个角色一个 TXT 文件，文件名就是网页显示的角色姓名，例如 `段回.txt`。请使用 UTF-8 编码。
- 在仓库中进入 `patches`，点击 Add file → Upload files，上传 TXT 并 Commit changes。GitHub Actions 会自动构建和发布，无需修改 HTML 或维护索引。
- 更新已有补丁：进入对应 TXT，点击铅笔图标，修改内容并提交；也可以上传同名文件覆盖。
- 删除示例或不再需要的补丁：打开 TXT 文件，使用右上方的更多操作菜单选择 Delete file，提交修改。
- 如果同一角色需要多个独立补丁，可用 `段回-补丁一.txt` 等文件名；各自作为独立条目显示。
- 支持文字、换行、Markdown 源码、HTML 标签、正则表达式；网页以纯文本展示并复制，不执行补丁中的代码。
- 所有上传的补丁源文件和部署后的网站均公开，请勿上传隐私或密钥。

## 文件说明

- `template.html`：网站界面、样式和交互。
- `patches/`：补丁 TXT 文件。
- `build.py`：自动读取 TXT，把文件名和正文生成到单页网站。
- `.github/workflows/deploy.yml`：自动构建和发布 GitHub Pages。

## 本地预览（可选）

安装 Python 3 后，在本文件夹中运行 `python build.py`（Windows 也可使用 `py build.py`），打开 `dist/index.html`。
无需安装其他依赖。浏览器可能限制本地文件的剪贴板权限；正式网站使用 HTTPS。
