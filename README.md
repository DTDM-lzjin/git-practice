# git-practice

课题组 Git 日常保存与同步的练习仓库，用一个转速换算示例演示 VS Code 的修改、提交和推送。

## 文件说明

- `arc/main.py`：将转速（rpm）换算为角速度（rad/s）。
- `.gitignore`：排除缓存、临时文件和本地数据。

## 运行

需要 Python 3，无第三方依赖。在项目根目录打开终端：

```bash
python3 arc/main.py
```

Windows 也可以使用 `python arc/main.py`。结果直接显示在终端，不读取或生成数据文件。

## 练习

修改 `arc/main.py` 中的 `speed_rpm`，保存后在 VS Code 的“源代码管理”中查看差异，点击文件旁的“+”，填写说明并提交，再推送到 GitHub。当前数字可以在 1200 和 1500 之间切换，便于反复练习。

练习分为两种方式：

- 单人维护：完成检查后，直接推送到远程 `main`，本地是否使用开发分支自行选择。
- 多人共同开发：从最新 `main` 创建开发分支，修改、检查并提交后推送该分支，再发起 PR；由作者以外的一名成员审查并合并到 `main`。

推送前逐行查看 diff，完成相关测试或计算验证，并更新相关文档。不要求配置 GitHub 自动测试。

完整操作说明与截图见飞书[《代码管理与同步》](https://my.feishu.cn/wiki/CDAAwSzxgizeurk4hvbc8vpwnyh)。
