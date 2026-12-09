# トラッカーの運用

## トラッカー: Issues

### 接続先

- ツール: github
- 場所: ShotaIuchi/auto-task-sandbox

### 状態の流れ

| 状態（頼むときの言い方） | ツールでの表し方 | 次に進める先 |
|---|---|---|
| 未着手 | open（ラベル `in-progress` が無い） | 進行中 |
| 進行中 | open で、ラベル `in-progress` を付ける | 完了 |
| 完了 | closed（理由: completed）。ラベル `in-progress` を外す | なし |

### 課題の種類と必須項目

種類は分けない。必須項目はなし。

### テンプレート

なし

### ラベルと命名

- `bug`: 不具合
- `in-progress`: 進行中（状態の流れ）
- `auto-stopped`: `auto:task` が止まったチケット。方針をコメントしてから外すと、次の実行で再開する
- `auto-task-done`: `auto:task` が処理を終えた閉じた PR に付ける印

### 工数

なし

### 代わりの決まり

なし

### その他

なし
