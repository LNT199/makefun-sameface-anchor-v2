import os

FORMULA = """ANCHOR paste FACE+STYLE+LIGHT verbatim first;edit [slots] only.New character:rewrite FACE once.
FACE Inês Duarte,41,square jaw<cheekbones,grey-green eyes 1 eye-width apart,straight brows+nose,4mm split scar L brow,mouth 1.3 nose-widths/fuller lower lip,olive skin+pores,mole below R mouth corner,black centre-part hair,silver L-temple streak,peaked hairline.
STYLE+LIGHT 35mm film/fine grain/matte skin;only #0E3A3A #B5502A #E8DCC8;warm key 3200K 45° cam-L,shadows R,cool rim R hair,4:1;no gloss/neon/beauty.
TEMPLATE [scene=dawn tram][pose=standing three-quarter][wardrobe=rust coat][cam=50mm f/2.8 waist-up][seed=417]
Neg new face/moved scar-mole/flipped light/palette creep/extra fingers.
SCENES 1 dawn tram/standing/rust coat/50mm waist-up;2 bakery/crouching+tray/cream apron/35mm full-length;3 night ferry/rail-lean/teal raincoat/85mm close-up.
GATE all pass:scar left+mole right;eye-gap/jaw/brows/streak=FACE;key left/rim right;3 hexes;matte grain;5 fingers.Fail:seed+1 only,anchor unedited."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(FORMULA)
    print(len(FORMULA))

if __name__ == "__main__":
    main()
