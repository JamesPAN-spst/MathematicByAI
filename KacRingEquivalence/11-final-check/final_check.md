# 课题② 终审与冻结记录（v4 → v5-final）

- 终审人：潘（作者本人），2026-12-04 15:33 UTC。
- 终审范围（潘原话）："终审我只看有没有一些大问题比如我的名字错了什么的。我看了，还行。……不过其他的没问题。可以发。"
- 未发给 GPT / Gemini：`review_final_prompt.md` 是为外部终审准备的提示词，最终没有使用，按原样存档。
- 冻结操作：只改日期行
  - v4：`\date{v4 (after third review round, for final check), December 4, 2026}`
  - v5-final：`\date{v5-final (frozen), December 4, 2026}`
  - 正文、证明、数字、代码、图都与 v4 相同（`diff` 只有第 41 行）。
- 复核：pdflatex 三遍，18 页，无 overfull、无未定义引用；四份内嵌脚本的 /F、/UF 名字正确，内容与 `code/` 下源文件逐字节一致；PDF 元数据和正文中没有真实姓名或邮箱。
- 排版反馈（潘）："下次写的时候干脆稍微行距大一点点，这次的有点挤。"本篇不改，下一篇起加大行距。
- 哈希见 `hashes.sha256` 的 v5-final 一节。
