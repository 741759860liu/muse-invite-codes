# Muse 邀请码互换墙 · 数据仓库

<p align="center">
  <b><a href="https://invite.plankhot.xyz/">invite.plankhot.xyz</a></b> 互换墙的邀请码数据，PR 合并后自动上墙。
</p>

<p align="center">
  <img alt="Validate" src="https://github.com/plank-bbbl/muse-invite-codes/actions/workflows/validate.yml/badge.svg">
  <img alt="License" src="https://img.shields.io/badge/license-MIT-blue.svg">
</p>

---

## 这是什么

[Muse 邀请码站](https://invite.plankhot.xyz/) 的互换墙不再接受站内提交，
改为 **GitHub PR 申请**：你的邀请码以一条记录的形式进这个仓库的
[`codes.json`](codes.json)，站长合并 PR 后，网站自动读取并上墙展示
（服务端缓存 5 分钟，合并后最多等 5 分钟）。

站长邀请码在网站置顶展示，不进这个文件，也不要提交它。

## 怎么提交自己的邀请码

1. Fork 本仓库；
2. 编辑 `codes.json`，在 `codes` 数组**末尾**加一条自己的记录：

   ```json
   {"code": "ABC123", "owner": "your-github-username", "note": "一句话备注，可空", "added_at": "2026-12-27"}
   ```

   也可以直接点这个链接在线编辑（GitHub 会自动帮你 fork 并开 PR）：
   <https://github.com/plank-bbbl/muse-invite-codes/edit/main/codes.json>
3. 提交 Pull Request，标题写 `add code ABC123` 即可；
4. 自动校验通过、站长合并后，邀请码自动出现在
   [互换墙](https://invite.plankhot.xyz/)。

## 规则

- 每人（每个 GitHub 账号）最多 **3** 个码；
- `code`：4–12 位大写字母数字，你自己的 Muse 邀请码；
- `owner`：你的 GitHub 用户名，必须和提 PR 的账号一致；
- `note`：备注，可空，最多 60 字；
- `added_at`：提交日期，`YYYY-MM-DD`；
- 不能重复提交已有的码，不能提交站长置顶码，不能提交别人的码；
- 只改 `codes.json`，一个 PR 只加自己的码，不要改动或删除别人的记录
  （删自己的码可以单独提 PR 删除自己那条）。

校验由 GitHub Actions 自动跑（[`scripts/validate.py`](scripts/validate.py)）：
JSON 合法、字段齐全、格式正确、码不重复、每人不超过 3 个。
校验不过 PR 会红叉，改好再推。

## 举报失效码

发现墙上的码失效，去 [Issues](https://github.com/plank-bbbl/muse-invite-codes/issues)
开一个 issue 写明是哪个码，站长确认后删码。

## 数据格式

```json
{
  "codes": [
    {"code": "ABC123", "owner": "someone", "note": "", "added_at": "2026-12-27"}
  ]
}
```

网站服务端读取
`https://raw.githubusercontent.com/plank-bbbl/muse-invite-codes/main/codes.json`，
缓存 5 分钟，拉取失败时用上次缓存兜底。

## 免责声明

互换墙的邀请码由用户通过 PR 自行提交，本站只做格式校验，
不保证每个码都有效。兑换规则与时限（加入 Muse 后 48 小时内）
以 Muse 官方为准。

## License

MIT © 2026 鈴木
