# word-ladder-blitz-solver

> 上级：taiqi-agent（通用调用规则与冲突优先级见本地控制面；本文件只放本仓专属规矩）
> 杂活信箱：5 分钟内小活就地委派便宜模型；异步杂活按本地控制面模板投进 `F:\taiqi-agent\queue\open\`

## 这仓是什么
make.fun 赏金参赛仓：基于双向 BFS 的精确 Word Ladder 求解器（`main.py`），对批量用例输出最少单字母替换步数（无解输出 `-1`）。

## 怎么跑
```sh
python3.13 -P -s main.py
```
运行说明见 `README.md`。

## 什么不能动（硬红线）
- **严禁改动 `main.py` 与 `README.md` 中的 make.fun 徽章与参赛元数据**（避免影响赏金判定）。
- 不改动 `LICENSE`。
- 公开仓禁止写入任何私有信息（账号、IP、域名、邮箱、私密路径等）。
