# Project_shanhai_website
shanhai website for game information

## PawFun Studios 发行门户

现有域名为 https://pawfunstudios.com/ 。根页面使用英文。简中、繁中、日文、韩文和西语后缀分别为 -zh-Hans、-zh-Hant、-ja、-ko、-es。首页 index → 独立游戏页 shanhai → #alpha 申请框。blog 和 post-* 是日志列表和文章。旧版首页源码在 _studio/templates/shanhai.html，原始图像在 img/。

### 以后如何改

1. 在本仓库新建分支。调整 _studio/content/portal.json 中的 games 数组，顺序即轮播和目录顺序。只含 id 的条目显示 Coming Soon。公布新作时参照首款补 name、可选语言名、art、character、logo 和 page。page 是独立详情页文件名去掉扩展名和语言后缀。需一并添加各语言详情页和 #alpha 入口，或为新作调整 _studio/portal.py 的按钮。
2. 修改 _studio/content/alpha.json 管理表单文字，content.json 管理导航。新增文章时参考 _studio/content/posts/studio-launch.json，文件名只用小写英文字母、数字和短横线。每种语言按标题和若干组小标题、正文填写。列表按文件名倒序，建议新文章带 YYYY-MM-DD- 前缀。只放准备公开的文章。删文或改文件名后还要移除对应生成的旧页面。
3. 本机双击 _preview.cmd，或使用 Python 3.11+ 在仓库根目录执行下方命令。只依赖标准库。网页可以直接双击打开。构建会覆盖同名产物，编辑模板和数据后重新生成，并将源码与产物一起提交。
4. 本地和非正式域名的表单不会发送邮箱。正式域名 HTTPS 仍使用原 Google Forms 地址。no-cors 不能验证表单最终入库，发布前请用测试邮箱人工核对并检查隐私说明。语言版本共用中英双语原版游戏 Logo。
5. 提交后再按发布计划推送分支、审核差异、合并。CNAME 保持原样。静态页面已生成，线上不需要 Python。仓库为公开仓库，禁止放任何密钥、未公开企划或玩家名单。

~~~sh
python _studio/build_site.py
python _studio/check_site.py
git status --short
git diff --check
~~~

### 首页封面

电脑和手机首屏直接播放原版 `img/npc_cat_idle.gif`，搭配原有山景 `img/computer_bg.png` 和 CSS 星轨。系统启用「减少动态效果」时，浏览器改用首帧 `img/pawfun-cat-still.png`。六种语言的品牌口号和按钮来自 `_studio/content/studio.json`，换行位置在 `_studio/portal.py` 的 `studio_cover`。品牌封面在游戏轮播前，游戏链接仍从 `#slide-1` 开始。

### 游戏预告

将 `_studio/content/portal.json` 中的游戏设为 `"revealed": false` 可保留游戏配置并在首页显示本地化的「敬请期待」。只有 id 的项目也显示占位。首款游戏隐藏时，旧详情页显示预告，官网不再提供该游戏的试玩入口。正式公布时将其设为 true，重新构建并运行检查。此开关只控制生成页面，原素材、模板和 Git 历史仍保留在仓库。

### 页脚社交账号

在 _studio/content/social.json 中填入各平台公开主页的 HTTPS 链接。留空时图标置灰且不可点击。重新生成后检查六语言页面。页脚使用四组带文字的社交入口，手机端每行两组。分类和显示名称在 _studio/studio.py 维护。小黑盒、抖音、TapTap 使用各自官网图标，其余图标来自 [Simple Icons v13](https://github.com/simple-icons/simple-icons/tree/13.0.0)，保存在 img/social 中，无需外部 CDN。合作、招聘、测试说明由 _studio/content/studio.json 维护。
