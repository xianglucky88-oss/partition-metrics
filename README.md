# partition-metrics

聚类质量评估参考库，包含外部标签对照、几何紧密度、层级聚类切分以及多次运行的一致性。 库使用 Python 3.11.2 标准库。在仓库根目录即可导入。

```sh
python3.11 -m unittest discover -s tests -v
docker build -t partition-metrics .
docker run --rm partition-metrics
```


```python
from partition_metrics import adjusted_rand, silhouette

assert adjusted_rand({'p1': 'old', 'p2': 'old'}, {'p2': 7, 'p1': 7}) == 1
by_sample, overall = silhouette([(0,), (1,), (10,), (11,)], ['A', 'A', 'B', 'B'])
```

外部评估按样本 ID 对齐，并拒绝不一致的样本集合。多次聚类的关联度允许样本缺席，仅统计双方共同出现的划分。几何评估使用内存向量，默认 Euclidean 距离。接受自定义距离的入口要求它对称且非负。距离矩阵的成本随样本数量平方增长。树状图按叶序编号，由下至上给每次合并分配后续编号。

## 稀疏证据共识

`evidence_consensus(partitions, minimum='0.5', min_runs=1, max_pairs=1_000_000)` 只存同时出现过的样本对。未观测的样本对与共同出现但同簇次数为零的样本对可分别识别。`max_pairs` 限制不同观测对的总数。

算法优先合并最低跨簇相似度最高的候选。合并需要两簇之间每一对样本均达到最低共同参与次数及相似度。结果附带两两计数和每次合并的最低跨簇相似度。叶节点编号按样本首次出现顺序分配，合并节点顺次追加，同分候选按节点编号比较。

### 按票数优化切分

```python
from partition_metrics import evidence_consensus, consensus_cut

runs = [dict.fromkeys('ab')] + [dict.fromkeys('cd')] * 8 + [{'c': 0, 'd': 1}]
forest = evidence_consensus(runs)
cut = consensus_cut(forest, 3, min_size=1)
assert cut.groups == (('a',), ('b',), ('c', 'd'))
```

每次共同出现计一票。`consensus_cut` 在已有合并森林内选择指定数量的子树，最小化与原始票相冲突的次数。同簇贡献反对票数，分簇贡献赞成票数，缺测贡献零。先按全分离计价，再把每对样本的改变量记入最近公共祖先。树内动态规划决定保留整簇或切分，森林间分配剩余名额。最小簇大小与树结构不兼容时抛出 `ValueError`。给定 N 个样本、E 条证据、K 个目标簇，切分阶段时间上界 O(E + N log N + NK²)，额外空间 O(NK + N)。最优性限于给定森林允许的切分。
