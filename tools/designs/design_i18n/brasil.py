"""Brasil: the Portuguese stays (it's the point); the English explanations under saudade and cafuné are in each language."""
from design_i18n import make

T = make([])
D = {
    "saudade-classic": make([
        ("(n.) a deep longing for", "(s.f.) a falta que se sente de", "(s.) un anhelo profundo por", "(n.) le manque profond de", "(pnl.) matinding pananabik sa",
         "(dt.) nỗi nhớ da diết", "（名）深深思念", "(명) 사랑하는 사람을", "(сущ.) глубокая тоска", "حنين عميق إلى"),
        ("someone you love", "alguém que se ama", "alguien que amas", "quelqu'un qu'on aime", "taong minamahal", "người mình thương", "所爱之人",
         "깊이 그리워하는 마음", "по любимому человеку", "من تحب")]),
    "cafune-classic": make([
        ("(n.) running your fingers", "(s.m.) o carinho de passar", "(s.) pasar los dedos", "(n.) passer les doigts", "(pnl.) paghaplos ng daliri",
         "(dt.) lùa ngón tay", "（名）用手指", "(명) 사랑하는 사람의", "(сущ.) когда пальцами", "تمرير الأصابع"),
        ("through the hair of", "os dedos nos cabelos de", "por el cabello de", "dans les cheveux de", "sa buhok ng", "vào mái tóc của", "轻抚",
         "머리카락을", "перебираешь волосы", "في شعر"),
        ("someone you love", "alguém que se ama", "alguien que amas", "quelqu'un qu'on aime", "taong minamahal", "người mình thương", "所爱之人的头发",
         "손가락으로 쓰다듬기", "любимого человека", "من تحب")]),
}
