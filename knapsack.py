# 品物のデータ (1ベースのインデックスに合わせるため、先頭にダミーを入れておきます)
# (容量, 値段) のタプル
items = [
    (0, 0),      # ダミー (品物0)
    (4, 6),      # 品物1
    (8, 12),     # 品物2
    (3, 4),      # 品物3
    (5, 3),      # 品物4
    (9, 7),      # 品物5
    (2, 1),      # 品物6
    (3, 3),      # 品物7
    (1, 2),      # 品物8
    (5, 7),      # 品物9
    (2, 3),      # 品物10
    (4, 4),      # 品物11
    (2, 2),      # 品物12
    (7, 10),     # 品物13
    (10, 13),    # 品物14
    (3, 5),      # 品物15
    (13, 16),    # 品物16
    (11, 14),    # 品物17
    (8, 9)       # 品物18
]

N = 18          # 品物の数
CAPACITY = 45   # ナップサックの容量

max_value = 0
best_combination = []

# 2^18 通りの組み合わせを全探索 (0 から 2^18 - 1 までループ)
for i in range(1 << N):
    current_weight = 0
    current_value = 0
    current_combination = []
    
    # 各品物を選ぶかどうかをビット演算で判定
    for j in range(N):
        # i の j 番目のビットが1なら、品物(j+1)を選ぶ
        if (i >> j) & 1:
            item_idx = j + 1
            current_weight += items[item_idx][0]
            current_value += items[item_idx][1]
            current_combination.append(item_idx)
            
    # 容量を超えておらず、これまでの最大価値を更新した場合
    if current_weight <= CAPACITY:
        if current_value > max_value:
            max_value = current_value
            best_combination = current_combination

# 結果の表示
print(f"最高値（総価格の最大）: {max_value}")
print(f"選んだ品物の組み合わせ: {best_combination}")
print(f"その時の総容量: {sum(items[idx][0] for idx in best_combination)}") 
#push練習

