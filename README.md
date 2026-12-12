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
