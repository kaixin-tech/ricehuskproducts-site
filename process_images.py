# -*- coding: utf-8 -*-
"""
ricehuskproducts.com 产品图规格化处理（本地 Python，不用 AI 生图）
只做：去近白/近色背景 -> 换燕麦纸白底 #F7F4EE -> 统一画布/居中/投影。
产品本体的形状、颜色、花色一律不动（只处理与背景连通的近背景像素）。
输出 1000x1000 WebP/JPG，供目录网格统一对齐使用。
"""
import os
from collections import deque
from PIL import Image, ImageFilter
import numpy as np

SRC = r"E:\WorkBuddyData\WorkBuddy\2026-08-10-17-29-39\kaixin-site\assets\img\products"
DST = r"E:\WorkBuddyData\ricehuskproducts-site\assets\img\products"
OAT = (247, 244, 238)  # #F7F4EE
CANVAS = 1000

# 源文件 -> 目标名。只选浅底棚拍、产品为主体的图。
# 筷/茶具无现成图 -> 不在此列，走占位卡。
ITEMS = [
    ("09-bowl/product-1.jpg", "bowl-nesting-set.jpg"),
    ("11-rice-bowl/product-1.jpg", "rice-bowl-single.jpg"),
    ("11-rice-bowl/product-3.jpg", "rice-bowl-brown.jpg"),
    ("06-square-plate/product-1.jpg", "square-plate-set.jpg"),
    ("07-round-plate/product-1.jpg", "round-plate-floral.jpg"),
    ("04-compartment-plate/product-1.jpg", "compartment-plate-green.jpg"),
    ("02-cup/product-1.jpg", "cup-natural-set.jpg"),
    ("02-cup/product-2.jpg", "cup-color-set.jpg"),
    ("05-lunch-box/product-1.jpg", "lunch-box-closed.jpg"),
    ("05-lunch-box/product-2.jpg", "lunch-box-open.jpg"),
    # 新增品类（2026-12-15）
    ("10-kids-set/product-1.jpg", "kids-dining-set.jpg"),
    ("01-chopping-board/product-3.jpg", "cutting-board-natural-set.jpg"),
    ("01-chopping-board/product-1.jpg", "cutting-board-colour-rim.jpg"),
    ("08-rolling-pin/product-1.jpg", "rolling-pin-pair.jpg"),
    ("08-rolling-pin/product-2.jpg", "rolling-pin-single.jpg"),
]


def flood_bg(arr, tol=18):
    """从四边做 BFS，标记与边缘连通且接近角点背景色的像素为背景。"""
    h, w = arr.shape[:2]
    corners = np.concatenate([
        arr[0, :8].reshape(-1, 3), arr[-1, :8].reshape(-1, 3),
        arr[:8, 0].reshape(-1, 3), arr[:8, -8:].reshape(-1, 3),
    ])
    bg_ref = np.median(corners, axis=0)
    dist = np.max(np.abs(arr.astype(np.int16) - bg_ref.astype(np.int16)), axis=2)
    base = dist <= tol

    seen = np.zeros((h, w), dtype=bool)
    q = deque()
    for x in range(w):
        for y in (0, h - 1):
            if base[y, x] and not seen[y, x]:
                seen[y, x] = True; q.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if base[y, x] and not seen[y, x]:
                seen[y, x] = True; q.append((y, x))
    while q:
        y, x = q.popleft()
        for ny, nx in ((y-1,x),(y+1,x),(y,x-1),(y,x+1)):
            if 0 <= ny < h and 0 <= nx < w and base[ny, nx] and not seen[ny, nx]:
                seen[ny, nx] = True; q.append((ny, nx))
    return seen


def strip_corner_logo(arr):
    """清掉左上角旧素材的 Kai Xin 商标。按 logo 色相判定 + 小范围膨胀，
    限定在左上区域；产品为暖棕色系，不在清除范围内。"""
    h, w = arr.shape[:2]
    r = arr[..., 0].astype(np.int16); g = arr[..., 1].astype(np.int16); b = arr[..., 2].astype(np.int16)
    # logo 色：高饱和绿/橙 + 浅色描边绿（菜板/儿童餐具图的 logo 是浅绿轮廓）
    # 严格限定左上角 34%×34% 区域：所有棚拍图产品居中，logo 区为空白，不碰产品本体
    strong = ((g > r + 25) & (g > b + 30) & (g > 110)) | ((r > g + 45) & (g > b + 25) & (r > 160))
    soft = (g > r + 4) & (g > b + 4) & (g > 120) & (r > 90)  # 浅绿描边 logo
    region = np.zeros((h, w), dtype=bool)
    region[:int(h * 0.34), :int(w * 0.34)] = True
    mark = (strong | soft) & region
    # 轻微膨胀吃掉描边抗锯齿，但仅在 logo 区内
    for _ in range(2):
        m = mark.copy()
        m[1:, :] |= mark[:-1, :]; m[:-1, :] |= mark[1:, :]
        m[:, 1:] |= mark[:, :-1]; m[:, :-1] |= mark[:, 1:]
        mark = m & region
    arr[mark] = OAT
    return arr


def process(src, dst):
    im = Image.open(src).convert("RGB")
    arr = np.array(im)
    arr = strip_corner_logo(arr)
    bg = flood_bg(arr)
    # 背景像素直接换燕麦白；前景不动
    arr[bg] = OAT
    im = Image.fromarray(arr)

    # 轻微羽化背景/前景交界，避免锯齿硬边；只作用于换过背景的图
    edge = Image.fromarray((bg.astype(np.uint8) * 255))
    edge = edge.filter(ImageFilter.GaussianBlur(0.6))
    blend = np.array(edge).astype(np.float32) / 255.0
    oat_layer = np.zeros_like(arr); oat_layer[:] = OAT
    out = arr.astype(np.float32) * (1 - blend[..., None]) + oat_layer * blend[..., None]
    im = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))

    # 非背景像素的 bbox -> 等比缩放居中
    inv = ~bg
    ys, xs = np.where(inv)
    if len(xs) == 0:
        ys, xs = np.arange(im.height), np.arange(im.width)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    crop = im.crop((x0, y0, x1 + 1, y1 + 1))

    canvas = Image.new("RGB", (CANVAS, CANVAS), OAT)
    max_side = int(CANVAS * 0.80)
    scale = min(max_side / crop.width, max_side / crop.height)
    new_size = (max(1, int(crop.width * scale)), max(1, int(crop.height * scale)))
    crop = crop.resize(new_size, Image.LANCZOS)
    canvas.paste(crop, ((CANVAS - new_size[0]) // 2, (CANVAS - new_size[1]) // 2))
    canvas.save(dst, "JPEG", quality=88, optimize=True, progressive=True)
    return os.path.getsize(dst)


def main():
    os.makedirs(DST, exist_ok=True)
    for rel, name in ITEMS:
        s = os.path.join(SRC, rel)
        d = os.path.join(DST, name)
        if not os.path.exists(s):
            print("MISSING", rel); continue
        size = process(s, d)
        print(f"OK {name}  {size//1024} KB")


if __name__ == "__main__":
    main()
