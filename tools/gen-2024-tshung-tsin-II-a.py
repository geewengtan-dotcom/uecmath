# -*- coding: utf-8 -*-
"""2024 沙巴崇正中学 高级数学 II 毕业考（UEC 模拟考, 22 OCT 2024）—— 32 题数据生成
试卷一 20 题选择题（40%，每题 2%）；试卷二 12 题作答题（60%），
A 三角 2 题、B 代数 4 题、C 解析几何 2 题、D 微积分 4 题，每组选 1–2 题，每题 10%。
原卷无官方答案，解答全部自行演算。
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
q = []

# ==================== 试卷一 · 选择题 ====================

q.append({
    "no": 1, "label": "1", "page": 2, "topic": "inverse-function", "marks": "2%",
    "topicZh": "反函数的求值", "topicEn": "Evaluating through an inverse function",
    "en": "The inverse function of $f(x)$ is $f^{-1}(x)=3-\\log_{2}x$. Find $f[f(1)]$.",
    "zh": "已知函数 $f(x)$ 的反函数为 $f^{-1}(x)=3-\\log_{2}x$，求 $f[f(1)]$。",
    "options": [
        {"zh": "$4$", "en": "$4$"},
        {"zh": "$3$", "en": "$3$"},
        {"zh": "$2$", "en": "$2$"},
        {"zh": "$\\dfrac{1}{2}$", "en": "$\\dfrac{1}{2}$"},
    ],
    "answer": 3, "status": "checked",
    "hint": "反函数就是把原式解出 $x$ 再互换字母：由 $y=3-\\log_{2}x$ 得 $x=2^{3-y}$，所以 $f(x)=2^{3-x}$。求出 $f$ 之后由内向外算两次即可。",
    "hintEn": "An inverse function just solves for $x$ and swaps letters: $y=3-\\log_{2}x$ gives $x=2^{3-y}$, so $f(x)=2^{3-x}$. Once $f$ is known, evaluate from the inside out.",
    "solution": [
        {"label": "还原 $f$", "labelEn": "Recover $f$",
         "text": "令 $y=f^{-1}(x)=3-\\log_{2}x$，则 $\\log_{2}x=3-y$，即 $x=2^{3-y}$。把 $x,y$ 互换得 $f(x)=2^{3-x}$。",
         "textEn": "Let $y=3-\\log_{2}x$; then $\\log_{2}x=3-y$, i.e. $x=2^{3-y}$. Swapping $x$ and $y$ gives $f(x)=2^{3-x}$."},
        {"label": "内层", "labelEn": "Inner value",
         "text": "$f(1)=2^{3-1}=2^{2}=4$。",
         "textEn": "$f(1)=2^{3-1}=2^{2}=4$."},
        {"label": "外层", "labelEn": "Outer value",
         "text": "$f[f(1)]=f(4)=2^{3-4}=2^{-1}=\\dfrac{1}{2}$，选 D。",
         "textEn": "$f[f(1)]=f(4)=2^{3-4}=2^{-1}=\\frac{1}{2}$, i.e. option D."},
    ],
})

q.append({
    "no": 2, "label": "2", "page": 2, "topic": "trigonometry", "marks": "2%",
    "topicZh": "三角分式的最值", "topicEn": "Minimum of a trigonometric fraction",
    "en": "Find the minimum value of $y=\\dfrac{2}{3\\sin\\theta-4\\cos\\theta+7}$.",
    "zh": "求 $y=\\dfrac{2}{3\\sin\\theta-4\\cos\\theta+7}$ 的最小值。",
    "options": [
        {"zh": "$\\dfrac{1}{6}$", "en": "$\\dfrac{1}{6}$"},
        {"zh": "$\\dfrac{1}{2}$", "en": "$\\dfrac{1}{2}$"},
        {"zh": "$1$", "en": "$1$"},
        {"zh": "$\\dfrac{3}{2}$", "en": "$\\dfrac{3}{2}$"},
    ],
    "answer": 0, "status": "checked",
    "hint": "先把 $3\\sin\\theta-4\\cos\\theta$ 合成 $R\\sin(\\theta-\\alpha)$（$R=\\sqrt{3^{2}+4^{2}}=5$），它的取值范围是 $[-5,5]$；分母恒正，所以 $y$ 的最小值出现在分母最大时。",
    "hintEn": "Write $3\\sin\\theta-4\\cos\\theta$ as $R\\sin(\\theta-\\alpha)$ with $R=\\sqrt{3^{2}+4^{2}}=5$, whose range is $[-5,5]$. The denominator is always positive, so $y$ is smallest when the denominator is largest.",
    "solution": [
        {"label": "合成", "labelEn": "Combine",
         "text": "$3\\sin\\theta-4\\cos\\theta=5\\sin(\\theta-\\alpha)$，其中 $\\tan\\alpha=\\dfrac{4}{3}$，故其值域为 $[-5,5]$。",
         "textEn": "$3\\sin\\theta-4\\cos\\theta=5\\sin(\\theta-\\alpha)$ with $\\tan\\alpha=\\frac{4}{3}$, so its range is $[-5,5]$."},
        {"label": "分母范围", "labelEn": "Range of the denominator",
         "text": "分母 $=5\\sin(\\theta-\\alpha)+7\\in[2,12]$，恒为正，因此 $y=\\dfrac{2}{\\text{分母}}\\in\\left[\\dfrac{2}{12},\\dfrac{2}{2}\\right]=\\left[\\dfrac{1}{6},1\\right]$。",
         "textEn": "Denominator $=5\\sin(\\theta-\\alpha)+7\\in[2,12]$, always positive, so $y=\\frac{2}{\\text{denominator}}\\in\\left[\\frac{2}{12},\\frac{2}{2}\\right]=\\left[\\frac{1}{6},1\\right]$."},
        {"label": "结论", "labelEn": "Conclusion",
         "text": "最小值 $\\dfrac{1}{6}$，在 $\\sin(\\theta-\\alpha)=-1$ 时取到，选 A。",
         "textEn": "The minimum is $\\frac{1}{6}$, attained when $\\sin(\\theta-\\alpha)=-1$; option A."},
    ],
})

q.append({
    "no": 3, "label": "3", "page": 2, "topic": "inverse-trig", "marks": "2%",
    "topicZh": "反三角方程", "topicEn": "An equation in inverse tangents",
    "en": "Solve the equation $\\tan^{-1}x+\\tan^{-1}\\dfrac{2(1-x)}{3}=\\dfrac{\\pi}{4}$.",
    "zh": "解方程 $\\tan^{-1}x+\\tan^{-1}\\dfrac{2(1-x)}{3}=\\dfrac{\\pi}{4}$。",
    "options": [
        {"zh": "$-3$，$2$", "en": "$-3$, $2$"},
        {"zh": "$-1$，$2$", "en": "$-1$, $2$"},
        {"zh": "$\\dfrac{1}{3}$，$2$", "en": "$\\dfrac{1}{3}$, $2$"},
        {"zh": "$\\dfrac{1}{2}$，$1$", "en": "$\\dfrac{1}{2}$, $1$"},
    ],
    "answer": 3, "status": "checked",
    "hint": "两边取正切，用 $\\tan(A+B)=\\dfrac{\\tan A+\\tan B}{1-\\tan A\\tan B}$，把方程化成一元二次方程；解完必须检验（$A+B$ 有可能跑出 $\\dfrac{\\pi}{4}$ 而差一个 $\\pi$）。",
    "hintEn": "Take tangents of both sides and use $\\tan(A+B)=\\frac{\\tan A+\\tan B}{1-\\tan A\\tan B}$ to obtain a quadratic; every root must be checked, since $A+B$ could differ from $\\frac{\\pi}{4}$ by $\\pi$.",
    "solution": [
        {"label": "取正切", "labelEn": "Take tangents",
         "text": "设 $A=\\tan^{-1}x$、$B=\\tan^{-1}\\dfrac{2(1-x)}{3}$，则 $\\tan(A+B)=\\dfrac{x+\\frac{2-2x}{3}}{1-x\\cdot\\frac{2-2x}{3}}=\\dfrac{x+2}{2x^{2}-2x+3}$（分子分母同乘 $3$）。",
         "textEn": "Let $A=\\tan^{-1}x$ and $B=\\tan^{-1}\\frac{2(1-x)}{3}$; then $\\tan(A+B)=\\frac{x+\\frac{2-2x}{3}}{1-x\\cdot\\frac{2-2x}{3}}=\\frac{x+2}{2x^{2}-2x+3}$ (multiply top and bottom by $3$)."},
        {"label": "列方程", "labelEn": "Form the equation",
         "text": "由 $A+B=\\dfrac{\\pi}{4}$ 得 $\\tan(A+B)=1$，即 $x+2=2x^{2}-2x+3$，整理得 $2x^{2}-3x+1=0$。",
         "textEn": "Since $A+B=\\frac{\\pi}{4}$, $\\tan(A+B)=1$, so $x+2=2x^{2}-2x+3$, i.e. $2x^{2}-3x+1=0$."},
        {"label": "解与检验", "labelEn": "Solve and check",
         "text": "$(2x-1)(x-1)=0\\Rightarrow x=\\dfrac{1}{2}$ 或 $x=1$。检验：$x=1$ 时 $A+B=\\dfrac{\\pi}{4}+0=\\dfrac{\\pi}{4}$ ✓；$x=\\dfrac12$ 时 $\\tan A=\\dfrac12$、$\\tan B=\\dfrac13$，$\\tan(A+B)=\\dfrac{\\frac12+\\frac13}{1-\\frac16}=1$ 且 $A+B\\in\\left(0,\\dfrac{\\pi}{2}\\right)$，故 $A+B=\\dfrac{\\pi}{4}$ ✓。选 D。",
         "textEn": "$(2x-1)(x-1)=0$, so $x=\\frac{1}{2}$ or $x=1$. Check: for $x=1$, $A+B=\\frac{\\pi}{4}+0=\\frac{\\pi}{4}$ ✓; for $x=\\frac12$, $\\tan A=\\frac12$ and $\\tan B=\\frac13$ give $\\tan(A+B)=\\frac{\\frac12+\\frac13}{1-\\frac16}=1$ with $A+B\\in\\left(0,\\frac{\\pi}{2}\\right)$, hence $A+B=\\frac{\\pi}{4}$ ✓. Option D."},
    ],
})

q.append({
    "no": 4, "label": "4", "page": 2, "topic": "remainder-theorem", "marks": "2%",
    "topicZh": "余式定理", "topicEn": "Remainder theorem",
    "en": "When $f(x)$ is divided by $x-1$, the remainder is $-1$; when it is divided by $x^{2}$, the remainder is $x-1$. Find the remainder when $f(x)$ is divided by $x^{2}(x-1)$.",
    "zh": "已知 $f(x)$ 除以 $x-1$ 的余式为 $-1$，除以 $x^{2}$ 的余式为 $x-1$。求 $f(x)$ 除以 $x^{2}(x-1)$ 的余式。",
    "options": [
        {"zh": "$-x^{2}+x-1$", "en": "$-x^{2}+x-1$"},
        {"zh": "$x^{2}-x-1$", "en": "$x^{2}-x-1$"},
        {"zh": "$x+1$", "en": "$x+1$"},
        {"zh": "$x$", "en": "$x$"},
    ],
    "answer": 0, "status": "checked",
    "hint": "除以三次式 $x^{2}(x-1)$，余式设为 $ax^{2}+bx+c$；再分别让它在「模 $x^{2}$」与「$x=1$」两种条件下与原条件吻合。",
    "hintEn": "For a cubic divisor the remainder is $ax^{2}+bx+c$. Match it against the two given conditions: modulo $x^{2}$, and at $x=1$.",
    "solution": [
        {"label": "设余式", "labelEn": "Set up the remainder",
         "text": "设 $f(x)=x^{2}(x-1)Q(x)+ax^{2}+bx+c$。",
         "textEn": "Write $f(x)=x^{2}(x-1)Q(x)+ax^{2}+bx+c$."},
        {"label": "模 $x^{2}$", "labelEn": "Modulo $x^{2}$",
         "text": "$f(x)$ 除以 $x^{2}$ 的余式为 $bx+c$，已知它是 $x-1$，故 $b=1$、$c=-1$。",
         "textEn": "Modulo $x^{2}$ the remainder of $f(x)$ is $bx+c$, which must equal $x-1$; hence $b=1$, $c=-1$."},
        {"label": "代 $x=1$", "labelEn": "Put $x=1$",
         "text": "$f(1)=-1$，而 $f(1)=a+b+c=a+1-1=a$，故 $a=-1$。",
         "textEn": "$f(1)=-1$, while $f(1)=a+b+c=a+1-1=a$; hence $a=-1$."},
        {"label": "答案", "labelEn": "Answer",
         "text": "余式 $=-x^{2}+x-1$，选 A。",
         "textEn": "The remainder is $-x^{2}+x-1$, i.e. option A."},
    ],
})

q.append({
    "no": 5, "label": "5", "page": 2, "topic": "determinant", "marks": "2%",
    "topicZh": "行列式的性质", "topicEn": "Properties of a determinant",
    "en": "Evaluate $\\begin{vmatrix}1&1&1\\\\x^{2}+4&x^{2}+9&x^{2}+16\\\\2&3&4\\end{vmatrix}$.",
    "zh": "求 $\\begin{vmatrix}1&1&1\\\\x^{2}+4&x^{2}+9&x^{2}+16\\\\2&3&4\\end{vmatrix}$ 的值。",
    "options": [
        {"zh": "$2$", "en": "$2$"},
        {"zh": "$x+2$", "en": "$x+2$"},
        {"zh": "$-2$", "en": "$-2$"},
        {"zh": "$0$", "en": "$0$"},
    ],
    "answer": 2, "status": "checked",
    "hint": "第二行每一项都含 $x^{2}$，把 $x^{2}\\times$（第一行）从第二行减掉，$x$ 就整行消失，剩下的只是一个数字行列式。",
    "hintEn": "Every entry of row 2 contains $x^{2}$; subtract $x^{2}\\times$(row 1) from row 2 and the $x$ disappears, leaving a numerical determinant.",
    "solution": [
        {"label": "行变换", "labelEn": "Row operation",
         "text": "$R_{2}\\to R_{2}-x^{2}R_{1}$ 得第二行为 $(4,9,16)$，行列式值不变：$\\begin{vmatrix}1&1&1\\\\4&9&16\\\\2&3&4\\end{vmatrix}$。",
         "textEn": "$R_{2}\\to R_{2}-x^{2}R_{1}$ makes row 2 equal to $(4,9,16)$ without changing the value: $\\begin{vmatrix}1&1&1\\\\4&9&16\\\\2&3&4\\end{vmatrix}$."},
        {"label": "展开", "labelEn": "Expand",
         "text": "$=1(9\\cdot4-16\\cdot3)-1(4\\cdot4-16\\cdot2)+1(4\\cdot3-9\\cdot2)=(36-48)-(16-32)+(12-18)=-12+16-6=-2$。",
         "textEn": "$=1(9\\cdot4-16\\cdot3)-1(4\\cdot4-16\\cdot2)+1(4\\cdot3-9\\cdot2)=(36-48)-(16-32)+(12-18)=-12+16-6=-2$."},
        {"label": "答案", "labelEn": "Answer",
         "text": "值为 $-2$，与 $x$ 无关，选 C。",
         "textEn": "The value is $-2$, independent of $x$; option C."},
    ],
})

q.append({
    "no": 6, "label": "6", "page": 2, "topic": "probability", "marks": "2%",
    "topicZh": "二项分布", "topicEn": "Binomial probability",
    "en": "The six faces of a fair dice are marked with six alphabets M, O, N, D, A, Y respectively. When the die is tossed three times, find the probability of obtaining vowels in at least two of the tosses.",
    "zh": "一枚均匀骰子的六个面分别标上字母 M、O、N、D、A、Y。掷这颗骰子三次，求至少两次掷出元音字母的概率。",
    "options": [
        {"zh": "$\\dfrac{1}{9}$", "en": "$\\dfrac{1}{9}$"},
        {"zh": "$\\dfrac{2}{9}$", "en": "$\\dfrac{2}{9}$"},
        {"zh": "$\\dfrac{7}{27}$", "en": "$\\dfrac{7}{27}$"},
        {"zh": "$\\dfrac{19}{27}$", "en": "$\\dfrac{19}{27}$"},
    ],
    "answer": 2, "status": "checked",
    "hint": "六个字母中元音只有 O 与 A 两个，所以单次掷出元音的概率 $p=\\dfrac{2}{6}=\\dfrac13$；三次独立，用二项分布算「恰好 2 次」与「3 次」之和。",
    "hintEn": "Only O and A are vowels, so $p=\\frac{2}{6}=\\frac13$ per toss. With three independent tosses, add the binomial probabilities of exactly 2 and exactly 3 vowels.",
    "solution": [
        {"label": "单次概率", "labelEn": "One toss",
         "text": "元音为 O、A 两个，$p=\\dfrac{2}{6}=\\dfrac13$，$q=\\dfrac23$。",
         "textEn": "The vowels are O and A, so $p=\\frac{2}{6}=\\frac13$ and $q=\\frac23$."},
        {"label": "至少两次", "labelEn": "At least two",
         "text": "$P=C_{2}^{3}\\left(\\dfrac13\\right)^{2}\\dfrac23+\\left(\\dfrac13\\right)^{3}=3\\cdot\\dfrac19\\cdot\\dfrac23+\\dfrac{1}{27}=\\dfrac{2}{9}+\\dfrac{1}{27}=\\dfrac{6}{27}+\\dfrac{1}{27}=\\dfrac{7}{27}$。",
         "textEn": "$P=C_{2}^{3}\\left(\\frac13\\right)^{2}\\frac23+\\left(\\frac13\\right)^{3}=3\\cdot\\frac19\\cdot\\frac23+\\frac{1}{27}=\\frac{2}{9}+\\frac{1}{27}=\\frac{6}{27}+\\frac{1}{27}=\\frac{7}{27}$."},
        {"label": "答案", "labelEn": "Answer",
         "text": "$\\dfrac{7}{27}$，选 C。",
         "textEn": "$\\frac{7}{27}$, i.e. option C."},
    ],
})

q.append({
    "no": 7, "label": "7", "page": 2, "topic": "permutation", "marks": "2%",
    "topicZh": "排列（元音不相邻）", "topicEn": "Permutations with non-adjacent vowels",
    "en": "Consider the permutations of all the letters in the word TRIANGLE; in how many ways can they be arranged such that all the vowels are not adjacent to each other?",
    "zh": "把单词 TRIANGLE 的所有字母排列，问有多少种排法使所有元音字母互不相邻？",
    "options": [
        {"zh": "$4320$", "en": "$4320$"},
        {"zh": "$14400$", "en": "$14400$"},
        {"zh": "$25920$", "en": "$25920$"},
        {"zh": "$40320$", "en": "$40320$"},
    ],
    "answer": 1, "status": "checked",
    "hint": "「互不相邻」的标准做法是插空：先把 5 个辅音排好，它们之间连同两端共有 6 个空位，再从这 6 个空位里挑 3 个放元音。",
    "hintEn": "Use gaps: arrange the 5 consonants first; the spaces between them and at the two ends give 6 gaps, choose 3 of them for the vowels.",
    "solution": [
        {"label": "分类", "labelEn": "Classify",
         "text": "TRIANGLE 共 8 个字母且互不相同，其中元音 A、E、I 共 3 个，辅音 T、R、N、G、L 共 5 个。",
         "textEn": "TRIANGLE has 8 distinct letters: 3 vowels A, E, I and 5 consonants T, R, N, G, L."},
        {"label": "排辅音", "labelEn": "Arrange the consonants",
         "text": "5 个辅音先排：$5!=120$ 种；排好后形成 $6$ 个空位（$\\_C\\_C\\_C\\_C\\_C\\_$）。",
         "textEn": "The 5 consonants can be arranged in $5!=120$ ways, creating 6 gaps ($\\_C\\_C\\_C\\_C\\_C\\_$)."},
        {"label": "插元音", "labelEn": "Insert the vowels",
         "text": "从 6 个空位中选 3 个放元音（每个空位最多一个），再排列这 3 个元音：$C_{3}^{6}\\times3!=20\\times6=120$。",
         "textEn": "Choose 3 of the 6 gaps for the vowels (at most one per gap) and arrange them: $C_{3}^{6}\\times3!=20\\times6=120$."},
        {"label": "合计", "labelEn": "Total",
         "text": "$120\\times120=14400$，选 B。",
         "textEn": "$120\\times120=14400$, i.e. option B."},
    ],
})

q.append({
    "no": 8, "label": "8", "page": 2, "topic": "binomial-expansion", "marks": "2%",
    "topicZh": "二项式（负分数指数）", "topicEn": "Binomial series with a fractional index",
    "en": "Find the coefficient of $x^{3}$ in the expansion of $\\dfrac{1}{\\sqrt{1-2x}}$.",
    "zh": "求 $\\dfrac{1}{\\sqrt{1-2x}}$ 的展开式中 $x^{3}$ 的系数。",
    "options": [
        {"zh": "$-\\dfrac{5}{2}$", "en": "$-\\frac{5}{2}$"},
        {"zh": "$-\\dfrac{1}{2}$", "en": "$-\\frac{1}{2}$"},
        {"zh": "$\\dfrac{1}{2}$", "en": "$\\frac{1}{2}$"},
        {"zh": "$\\dfrac{5}{2}$", "en": "$\\frac{5}{2}$"},
    ],
    "answer": 3, "status": "checked",
    "hint": "先写成 $(1-2x)^{-1/2}$，再用广义二项式定理；第 $r$ 项是 $C_{r}^{-1/2}(-2x)^{r}$，注意 $(-2)^{3}=-8$ 与三个负系数相乘的符号。",
    "hintEn": "Write it as $(1-2x)^{-1/2}$ and use the general binomial theorem: the $r$-th term is $C_{r}^{-1/2}(-2x)^{r}$. Watch the sign from $(-2)^{3}=-8$ multiplied by three negative coefficients.",
    "solution": [
        {"label": "改写成负指数", "labelEn": "Negative index",
         "text": "$\\dfrac{1}{\\sqrt{1-2x}}=(1-2x)^{-1/2}=1+\\left(-\\dfrac12\\right)(-2x)+\\dfrac{\\left(-\\frac12\\right)\\left(-\\frac32\\right)}{2!}(-2x)^{2}+\\cdots$",
         "textEn": "$\\frac{1}{\\sqrt{1-2x}}=(1-2x)^{-1/2}=1+\\left(-\\frac12\\right)(-2x)+\\frac{\\left(-\\frac12\\right)\\left(-\\frac32\\right)}{2!}(-2x)^{2}+\\cdots$"},
        {"label": "$x^{3}$ 项", "labelEn": "The $x^{3}$ term",
         "text": "系数 $=C_{3}^{-1/2}(-2)^{3}=\\dfrac{\\left(-\\frac12\\right)\\left(-\\frac32\\right)\\left(-\\frac52\\right)}{3!}\\cdot(-8)=\\dfrac{-\\frac{15}{8}}{6}\\cdot(-8)=\\left(-\\dfrac{15}{48}\\right)(-8)=\\dfrac{120}{48}=\\dfrac{5}{2}$。",
         "textEn": "Coefficient $=C_{3}^{-1/2}(-2)^{3}=\\frac{\\left(-\\frac12\\right)\\left(-\\frac32\\right)\\left(-\\frac52\\right)}{3!}\\cdot(-8)=\\frac{-\\frac{15}{8}}{6}\\cdot(-8)=\\left(-\\frac{15}{48}\\right)(-8)=\\frac{120}{48}=\\frac{5}{2}$."},
        {"label": "答案", "labelEn": "Answer",
         "text": "系数为 $\\dfrac{5}{2}$，选 D。",
         "textEn": "The coefficient is $\\frac{5}{2}$, i.e. option D."},
    ],
})

q.append({
    "no": 9, "label": "9", "page": 2, "topic": "vectors", "marks": "2%",
    "topicZh": "向量的垂直条件", "topicEn": "Perpendicularity of vectors",
    "en": "Given $\\underline{a}\\perp\\underline{b}$, where $|\\underline{a}|=2$ and $|\\underline{b}|=1$. Suppose that $\\underline{a}+(k-4)\\underline{b}$ is perpendicular to $\\underline{a}+k\\underline{b}$, find the value of $k$.",
    "zh": "已知 $\\underline{a}\\perp\\underline{b}$，$|\\underline{a}|=2$、$|\\underline{b}|=1$。若 $\\underline{a}+(k-4)\\underline{b}$ 与 $\\underline{a}+k\\underline{b}$ 互相垂直，求 $k$ 的值。",
    "options": [
        {"zh": "$-2$", "en": "$-2$"}, {"zh": "$-1$", "en": "$-1$"},
        {"zh": "$1$", "en": "$1$"}, {"zh": "$2$", "en": "$2$"},
    ],
    "answer": 3, "status": "checked",
    "hint": "垂直 $\\Leftrightarrow$ 内积为零。展开内积时用到 $\\underline{a}\\cdot\\underline{b}=0$、$\\underline{a}\\cdot\\underline{a}=4$、$\\underline{b}\\cdot\\underline{b}=1$。",
    "hintEn": "Perpendicular means zero dot product. In the expansion use $\\underline{a}\\cdot\\underline{b}=0$, $\\underline{a}\\cdot\\underline{a}=4$ and $\\underline{b}\\cdot\\underline{b}=1$.",
    "solution": [
        {"label": "展开内积", "labelEn": "Expand the dot product",
         "text": "$\\left[\\underline{a}+(k-4)\\underline{b}\\right]\\cdot\\left[\\underline{a}+k\\underline{b}\\right]=|\\underline{a}|^{2}+(2k-4)\\underline{a}\\cdot\\underline{b}+k(k-4)|\\underline{b}|^{2}$。",
         "textEn": "$\\left[\\underline{a}+(k-4)\\underline{b}\\right]\\cdot\\left[\\underline{a}+k\\underline{b}\\right]=|\\underline{a}|^{2}+(2k-4)\\underline{a}\\cdot\\underline{b}+k(k-4)|\\underline{b}|^{2}$."},
        {"label": "代入", "labelEn": "Substitute",
         "text": "$\\underline{a}\\cdot\\underline{b}=0$，故 $4+k(k-4)=0$，即 $k^{2}-4k+4=0$。",
         "textEn": "Since $\\underline{a}\\cdot\\underline{b}=0$, $4+k(k-4)=0$, i.e. $k^{2}-4k+4=0$."},
        {"label": "答案", "labelEn": "Answer",
         "text": "$(k-2)^{2}=0\\Rightarrow k=2$，选 D。",
         "textEn": "$(k-2)^{2}=0$, so $k=2$; option D."},
    ],
})

q.append({
    "no": 10, "label": "10", "page": 2, "topic": "inequality", "marks": "2%",
    "topicZh": "无理不等式", "topicEn": "An irrational inequality",
    "en": "Solve the inequality $\\sqrt{x+2}>x$.",
    "zh": "解不等式 $\\sqrt{x+2}>x$。",
    "options": [
        {"zh": "$-2<x<2$", "en": "$-2<x<2$"},
        {"zh": "$-2\\le x<2$", "en": "$-2\\le x<2$"},
        {"zh": "$-1<x<2$", "en": "$-1<x<2$"},
        {"zh": "$0<x<2$", "en": "$0<x<2$"},
    ],
    "answer": 1, "status": "checked",
    "hint": "先写定义域 $x\\ge-2$。当 $x<0$ 时左边非负、右边为负，一定成立；当 $x\\ge0$ 时两边非负，才可以平方。最后取并集，注意 $x=-2$ 时 $0>-2$ 成立。",
    "hintEn": "The domain is $x\\ge-2$. For $x<0$ the left side is non-negative while the right side is negative, so all such $x$ work; for $x\\ge0$ both sides are non-negative and squaring is valid. Take the union, and note $x=-2$ works since $0>-2$.",
    "solution": [
        {"label": "分段一", "labelEn": "Case 1",
         "text": "定义域 $x\\ge-2$。若 $-2\\le x<0$，则 $\\sqrt{x+2}\\ge0>x$，恒成立。",
         "textEn": "Domain $x\\ge-2$. If $-2\\le x<0$ then $\\sqrt{x+2}\\ge0>x$, always true."},
        {"label": "分段二", "labelEn": "Case 2",
         "text": "若 $x\\ge0$，两边平方：$x+2>x^{2}\\Rightarrow x^{2}-x-2<0\\Rightarrow(x-2)(x+1)<0\\Rightarrow-1<x<2$，配合 $x\\ge0$ 得 $0\\le x<2$。",
         "textEn": "If $x\\ge0$, squaring gives $x+2>x^{2}$, i.e. $x^{2}-x-2<0$, so $(x-2)(x+1)<0$ and $-1<x<2$; with $x\\ge0$ this is $0\\le x<2$."},
        {"label": "取并集", "labelEn": "Union",
         "text": "$-2\\le x<2$，选 B。（$x=-2$ 时 $\\sqrt0=0>-2$ ✓，故左端取等号。）",
         "textEn": "$-2\\le x<2$, i.e. option B. (At $x=-2$, $\\sqrt0=0>-2$ ✓, so the left end is included.)"},
    ],
})

q.append({
    "no": 11, "label": "11", "page": 2, "topic": "complex", "marks": "2%",
    "topicZh": "复数的共轭", "topicEn": "Conjugate of a complex number",
    "en": "If $z=\\dfrac{-1+i}{\\sqrt{2}}$, find the value of $z+\\overline{z}$.",
    "zh": "若 $z=\\dfrac{-1+i}{\\sqrt{2}}$，求 $z+\\overline{z}$ 的值。",
    "options": [
        {"zh": "$-\\sqrt{2}$", "en": "$-\\sqrt{2}$"},
        {"zh": "$-\\sqrt{2}i$", "en": "$-\\sqrt{2}i$"},
        {"zh": "$\\sqrt{2}$", "en": "$\\sqrt{2}$"},
        {"zh": "$\\sqrt{2}i$", "en": "$\\sqrt{2}i$"},
    ],
    "answer": 0, "status": "checked",
    "issue": "原卷此处的符号是 $z+\\overline{z}$（共轭），扫描件上标模糊、看起来像 $z+z^{2}$；若按 $z+z^{2}$ 计算得 $-\\dfrac{1}{\\sqrt{2}}-\\left(1-\\dfrac{1}{\\sqrt{2}}\\right)i$，不在任何选项中，故按 $z+\\overline{z}$ 录入。",
    "issueEn": "The symbol printed is $z+\\overline{z}$ (conjugate) but the bar is blurred in the scan and reads like $z+z^{2}$; with $z+z^{2}$ one gets $-\\frac{1}{\\sqrt{2}}-\\left(1-\\frac{1}{\\sqrt{2}}\\right)i$, which matches no option, so $z+\\overline{z}$ is used.",
    "hint": "$z+\\overline{z}=2\\operatorname{Re}(z)$，直接把实部乘 2 即可；也可先写 $z=\\operatorname{cis}\\dfrac{3\\pi}{4}$ 再取共轭。",
    "hintEn": "$z+\\overline{z}=2\\operatorname{Re}(z)$: just double the real part. Alternatively write $z=\\operatorname{cis}\\frac{3\\pi}{4}$ and conjugate.",
    "solution": [
        {"label": "分离实虚部", "labelEn": "Real and imaginary parts",
         "text": "$z=-\\dfrac{1}{\\sqrt{2}}+\\dfrac{1}{\\sqrt{2}}i$，$\\overline{z}=-\\dfrac{1}{\\sqrt{2}}-\\dfrac{1}{\\sqrt{2}}i$。",
         "textEn": "$z=-\\frac{1}{\\sqrt{2}}+\\frac{1}{\\sqrt{2}}i$ and $\\overline{z}=-\\frac{1}{\\sqrt{2}}-\\frac{1}{\\sqrt{2}}i$."},
        {"label": "相加", "labelEn": "Add",
         "text": "$z+\\overline{z}=-\\dfrac{2}{\\sqrt{2}}=-\\sqrt{2}$。",
         "textEn": "$z+\\overline{z}=-\\frac{2}{\\sqrt{2}}=-\\sqrt{2}$."},
        {"label": "另解", "labelEn": "Alternative",
         "text": "$z=\\operatorname{cis}\\dfrac{3\\pi}{4}$，故 $z+\\overline{z}=2\\cos\\dfrac{3\\pi}{4}=-\\sqrt{2}$，选 A。",
         "textEn": "$z=\\operatorname{cis}\\frac{3\\pi}{4}$, so $z+\\overline{z}=2\\cos\\frac{3\\pi}{4}=-\\sqrt{2}$; option A."},
    ],
})

q.append({
    "no": 12, "label": "12", "page": 3, "topic": "cubic-roots", "marks": "2%",
    "topicZh": "三次方程根的对称式", "topicEn": "Symmetric function of the roots of a cubic",
    "en": "Let $\\alpha,\\beta,\\gamma$ be the three roots of the equation $x^{3}-x+2=0$, find the value of $\\dfrac{1}{\\alpha}+\\dfrac{1}{\\beta}+\\dfrac{1}{\\gamma}$.",
    "zh": "设 $\\alpha,\\beta,\\gamma$ 是方程 $x^{3}-x+2=0$ 的三个根，求 $\\dfrac{1}{\\alpha}+\\dfrac{1}{\\beta}+\\dfrac{1}{\\gamma}$ 的值。",
    "options": [
        {"zh": "$-1$", "en": "$-1$"}, {"zh": "$-\\dfrac{1}{2}$", "en": "$-\\frac{1}{2}$"},
        {"zh": "$\\dfrac{1}{2}$", "en": "$\\frac{1}{2}$"}, {"zh": "$1$", "en": "$1$"},
    ],
    "answer": 2, "status": "checked",
    "hint": "通分：$\\dfrac{1}{\\alpha}+\\dfrac{1}{\\beta}+\\dfrac{1}{\\gamma}=\\dfrac{\\alpha\\beta+\\beta\\gamma+\\gamma\\alpha}{\\alpha\\beta\\gamma}$，分子分母都可以直接用韦达定理读出。",
    "hintEn": "Put over a common denominator: $\\frac{1}{\\alpha}+\\frac{1}{\\beta}+\\frac{1}{\\gamma}=\\frac{\\alpha\\beta+\\beta\\gamma+\\gamma\\alpha}{\\alpha\\beta\\gamma}$; both numerator and denominator come straight from Vieta's formulas.",
    "solution": [
        {"label": "韦达定理", "labelEn": "Vieta",
         "text": "$x^{3}+0x^{2}-x+2=0$，故 $\\alpha+\\beta+\\gamma=0$，$\\alpha\\beta+\\beta\\gamma+\\gamma\\alpha=-1$，$\\alpha\\beta\\gamma=-2$。",
         "textEn": "$x^{3}+0x^{2}-x+2=0$, so $\\alpha+\\beta+\\gamma=0$, $\\alpha\\beta+\\beta\\gamma+\\gamma\\alpha=-1$ and $\\alpha\\beta\\gamma=-2$."},
        {"label": "通分", "labelEn": "Common denominator",
         "text": "$\\dfrac{1}{\\alpha}+\\dfrac{1}{\\beta}+\\dfrac{1}{\\gamma}=\\dfrac{\\alpha\\beta+\\beta\\gamma+\\gamma\\alpha}{\\alpha\\beta\\gamma}=\\dfrac{-1}{-2}=\\dfrac{1}{2}$，选 C。",
         "textEn": "$\\frac{1}{\\alpha}+\\frac{1}{\\beta}+\\frac{1}{\\gamma}=\\frac{\\alpha\\beta+\\beta\\gamma+\\gamma\\alpha}{\\alpha\\beta\\gamma}=\\frac{-1}{-2}=\\frac{1}{2}$, i.e. option C."},
    ],
})

q.append({
    "no": 13, "label": "13", "page": 3, "topic": "polar", "marks": "2%",
    "topicZh": "极坐标下的三角形面积", "topicEn": "Area of a triangle in polar coordinates",
    "en": "Given the polar coordinates of $P$ and $Q$ are $\\left(1,\\dfrac{\\pi}{6}\\right)$ and $\\left(-2,\\dfrac{2\\pi}{3}\\right)$ respectively, and $O$ is the origin. Find the area of $\\triangle OPQ$.",
    "zh": "已知点 $P$、$Q$ 的极坐标分别为 $\\left(1,\\dfrac{\\pi}{6}\\right)$ 与 $\\left(-2,\\dfrac{2\\pi}{3}\\right)$，$O$ 为极点。求 $\\triangle OPQ$ 的面积。",
    "options": [
        {"zh": "$\\dfrac{1}{4}$", "en": "$\\frac{1}{4}$"}, {"zh": "$\\dfrac{\\sqrt{3}}{2}$", "en": "$\\frac{\\sqrt{3}}{2}$"},
        {"zh": "$1$", "en": "$1$"}, {"zh": "$\\dfrac{\\pi}{3}$", "en": "$\\frac{\\pi}{3}$"},
    ],
    "answer": 2, "status": "checked",
    "hint": "$Q$ 的极径是负数，方向要反一个 $\\pi$（等价于 $(2,\\frac{2\\pi}{3}+\\pi)=(2,\\frac{5\\pi}{3})$），再用 $S=\\dfrac12 r_{1}r_{2}\\sin\\theta$ 求面积。",
    "hintEn": "$Q$ has a negative radius, so its direction shifts by $\\pi$: $(2,\\frac{2\\pi}{3}+\\pi)=(2,\\frac{5\\pi}{3})$. Then use $S=\\frac12 r_1r_2\\sin\\theta$.",
    "solution": [
        {"label": "化成直角坐标", "labelEn": "To rectangular coordinates",
         "text": "$P\\left(\\cos\\dfrac{\\pi}{6},\\sin\\dfrac{\\pi}{6}\\right)=\\left(\\dfrac{\\sqrt3}{2},\\dfrac12\\right)$；$Q$：$r=-2$ 表示方向相反，$Q=\\left(-2\\cos\\dfrac{2\\pi}{3},-2\\sin\\dfrac{2\\pi}{3}\\right)=\\left(1,-\\sqrt{3}\\right)$。",
         "textEn": "$P\\left(\\cos\\frac{\\pi}{6},\\sin\\frac{\\pi}{6}\\right)=\\left(\\frac{\\sqrt3}{2},\\frac12\\right)$; for $Q$, $r=-2$ reverses the direction, so $Q=\\left(-2\\cos\\frac{2\\pi}{3},-2\\sin\\frac{2\\pi}{3}\\right)=\\left(1,-\\sqrt{3}\\right)$."},
        {"label": "面积", "labelEn": "Area",
         "text": "$S=\\dfrac12|x_{P}y_{Q}-x_{Q}y_{P}|=\\dfrac12\\left|\\dfrac{\\sqrt3}{2}\\cdot(-\\sqrt3)-1\\cdot\\dfrac12\\right|=\\dfrac12\\left|-\\dfrac32-\\dfrac12\\right|=\\dfrac12\\cdot2=1$。",
         "textEn": "$S=\\frac12|x_{P}y_{Q}-x_{Q}y_{P}|=\\frac12\\left|\\frac{\\sqrt3}{2}\\cdot(-\\sqrt3)-1\\cdot\\frac12\\right|=\\frac12\\left|-\\frac32-\\frac12\\right|=\\frac12\\cdot2=1$."},
        {"label": "另解", "labelEn": "Alternative",
         "text": "极坐标直接算：$S=\\dfrac12 r_{1}r_{2}\\left|\\sin(\\theta_{2}-\\theta_{1})\\right|=\\dfrac12\\cdot1\\cdot2\\cdot\\left|\\sin\\dfrac{\\pi}{2}\\right|=1$，选 C。",
         "textEn": "Directly in polar form: $S=\\frac12 r_1r_2\\left|\\sin(\\theta_2-\\theta_1)\\right|=\\frac12\\cdot1\\cdot2\\cdot\\left|\\sin\\frac{\\pi}{2}\\right|=1$; option C."},
    ],
})

q.append({
    "no": 14, "label": "14", "page": 3, "topic": "parametric", "marks": "2%",
    "topicZh": "参数方程的切线斜率", "topicEn": "Gradient of a parametric curve",
    "en": "Find the gradient of the tangent to the curve $x=\\dfrac{3at}{1+t^{3}}$, $y=\\dfrac{3at^{2}}{1+t^{3}}$ at the point where $t=\\dfrac12$.",
    "zh": "求曲线 $x=\\dfrac{3at}{1+t^{3}}$、$y=\\dfrac{3at^{2}}{1+t^{3}}$ 在 $t=\\dfrac12$ 处的切线斜率。",
    "options": [
        {"zh": "$\\dfrac{1}{8}$", "en": "$\\frac{1}{8}$"}, {"zh": "$\\dfrac{3}{8}$", "en": "$\\frac{3}{8}$"},
        {"zh": "$\\dfrac{3}{4}$", "en": "$\\frac{3}{4}$"}, {"zh": "$\\dfrac{5}{4}$", "en": "$\\frac{5}{4}$"},
    ],
    "answer": 3, "status": "checked",
    "hint": "$\\dfrac{dy}{dx}=\\dfrac{dy/dt}{dx/dt}$。对两个分式分别用商法则，$3a$ 会约掉，先化简再代入 $t=\\dfrac12$ 更快。",
    "hintEn": "$\\frac{dy}{dx}=\\frac{dy/dt}{dx/dt}$. Apply the quotient rule to each fraction; the $3a$ cancels, so simplify before substituting $t=\\frac12$.",
    "solution": [
        {"label": "分别求导", "labelEn": "Differentiate",
         "text": "$\\dfrac{dx}{dt}=\\dfrac{3a(1+t^{3})-3at\\cdot3t^{2}}{(1+t^{3})^{2}}=\\dfrac{3a(1-2t^{3})}{(1+t^{3})^{2}}$；$\\dfrac{dy}{dt}=\\dfrac{6at(1+t^{3})-3at^{2}\\cdot3t^{2}}{(1+t^{3})^{2}}=\\dfrac{3a(2t-t^{4})}{(1+t^{3})^{2}}$。",
         "textEn": "$\\frac{dx}{dt}=\\frac{3a(1+t^{3})-3at\\cdot3t^{2}}{(1+t^{3})^{2}}=\\frac{3a(1-2t^{3})}{(1+t^{3})^{2}}$; $\\frac{dy}{dt}=\\frac{6at(1+t^{3})-3at^{2}\\cdot3t^{2}}{(1+t^{3})^{2}}=\\frac{3a(2t-t^{4})}{(1+t^{3})^{2}}$."},
        {"label": "相除", "labelEn": "Divide",
         "text": "$\\dfrac{dy}{dx}=\\dfrac{2t-t^{4}}{1-2t^{3}}$。",
         "textEn": "$\\frac{dy}{dx}=\\frac{2t-t^{4}}{1-2t^{3}}$."},
        {"label": "代入 $t=\\frac12$", "labelEn": "Put $t=\\frac12$",
         "text": "分子 $=1-\\dfrac{1}{16}=\\dfrac{15}{16}$，分母 $=1-\\dfrac14=\\dfrac34$，故 $\\dfrac{dy}{dx}=\\dfrac{15}{16}\\cdot\\dfrac43=\\dfrac54$，选 D。",
         "textEn": "Numerator $=1-\\frac{1}{16}=\\frac{15}{16}$, denominator $=1-\\frac14=\\frac34$, so $\\frac{dy}{dx}=\\frac{15}{16}\\cdot\\frac43=\\frac54$; option D."},
    ],
})

q.append({
    "no": 15, "label": "15", "page": 3, "topic": "parabola", "marks": "2%",
    "topicZh": "抛物线的焦点", "topicEn": "Focus of a parabola",
    "en": "Find the coordinates of the focus of the parabola $(y-2)^{2}=2x+6$.",
    "zh": "求抛物线 $(y-2)^{2}=2x+6$ 的焦点坐标。",
    "options": [
        {"zh": "$(3,-2)$", "en": "$(3,-2)$"},
        {"zh": "$\\left(\\dfrac{1}{2},-2\\right)$", "en": "$\\left(\\frac{1}{2},-2\\right)$"},
        {"zh": "$\\left(\\dfrac{1}{2},2\\right)$", "en": "$\\left(\\frac{1}{2},2\\right)$"},
        {"zh": "$\\left(-\\dfrac{5}{2},2\\right)$", "en": "$\\left(-\\frac{5}{2},2\\right)$"},
    ],
    "answer": 3, "status": "checked",
    "hint": "先配方成标准形 $(y-k)^{2}=4p(x-h)$：这里 $4p=2$、顶点是 $(-3,2)$，开口朝右，焦点在顶点右边 $p$ 处。",
    "hintEn": "Write it in the standard form $(y-k)^{2}=4p(x-h)$: here $4p=2$ with vertex $(-3,2)$; it opens to the right, so the focus is $p$ to the right of the vertex.",
    "solution": [
        {"label": "标准形", "labelEn": "Standard form",
         "text": "$(y-2)^{2}=2(x+3)$，顶点 $(-3,2)$，$4p=2\\Rightarrow p=\\dfrac12$，开口朝右。",
         "textEn": "$(y-2)^{2}=2(x+3)$: vertex $(-3,2)$, $4p=2$ so $p=\\frac12$, opening to the right."},
        {"label": "焦点", "labelEn": "Focus",
         "text": "焦点 $\\left(-3+\\dfrac12,\\,2\\right)=\\left(-\\dfrac52,2\\right)$，选 D。",
         "textEn": "Focus $\\left(-3+\\frac12,\\,2\\right)=\\left(-\\frac52,2\\right)$; option D."},
    ],
})

q.append({
    "no": 16, "label": "16", "page": 3, "topic": "hyperbola", "marks": "2%",
    "topicZh": "双曲线的准线", "topicEn": "Directrices of a hyperbola",
    "en": "Find the equation of the directrices of the hyperbola $\\dfrac{(y+2)^{2}}{4}-\\dfrac{x^{2}}{5}=1$.",
    "zh": "求双曲线 $\\dfrac{(y+2)^{2}}{4}-\\dfrac{x^{2}}{5}=1$ 的准线方程。",
    "options": [
        {"zh": "$y=-\\dfrac{2}{3}$，$y=-\\dfrac{10}{3}$", "en": "$y=-\\frac{2}{3}$, $y=-\\frac{10}{3}$"},
        {"zh": "$y=\\dfrac{4}{3}$，$y=-\\dfrac{4}{3}$", "en": "$y=\\frac{4}{3}$, $y=-\\frac{4}{3}$"},
        {"zh": "$x=\\dfrac{5}{3}$，$x=-\\dfrac{5}{3}$", "en": "$x=\\frac{5}{3}$, $x=-\\frac{5}{3}$"},
        {"zh": "$y=\\dfrac{10}{3}$，$y=\\dfrac{2}{3}$", "en": "$y=\\frac{10}{3}$, $y=\\frac{2}{3}$"},
    ],
    "answer": 0, "status": "checked",
    "hint": "实轴沿 $y$ 方向，准线是水平线 $y+2=\\pm\\dfrac{a^{2}}{c}$。先算 $a^{2}=4$、$b^{2}=5$、$c^{2}=a^{2}+b^{2}=9$。",
    "hintEn": "The transverse axis is vertical, so the directrices are horizontal lines $y+2=\\pm\\frac{a^{2}}{c}$. First compute $a^{2}=4$, $b^{2}=5$ and $c^{2}=a^{2}+b^{2}=9$.",
    "solution": [
        {"label": "定参数", "labelEn": "Parameters",
         "text": "$a^{2}=4$（$y$ 项在前，实轴竖直）、$b^{2}=5$，故 $c^{2}=a^{2}+b^{2}=9$，$c=3$。",
         "textEn": "$a^{2}=4$ (the $y$-term comes first, so the transverse axis is vertical), $b^{2}=5$, hence $c^{2}=a^{2}+b^{2}=9$ and $c=3$."},
        {"label": "准线", "labelEn": "Directrices",
         "text": "$y+2=\\pm\\dfrac{a^{2}}{c}=\\pm\\dfrac43$，即 $y=-2\\pm\\dfrac43$，得 $y=-\\dfrac23$ 与 $y=-\\dfrac{10}{3}$，选 A。",
         "textEn": "$y+2=\\pm\\frac{a^{2}}{c}=\\pm\\frac43$, i.e. $y=-2\\pm\\frac43$, giving $y=-\\frac23$ and $y=-\\frac{10}{3}$; option A."},
    ],
})

q.append({
    "no": 17, "label": "17", "page": 3, "topic": "limit", "marks": "2%",
    "topicZh": "根式极限（有理化）", "topicEn": "A limit by rationalising",
    "en": "Find $\\lim\\limits_{x\\to\\infty}\\left(\\sqrt{x^{2}+2x}-x\\right)$.",
    "zh": "求 $\\lim\\limits_{x\\to\\infty}\\left(\\sqrt{x^{2}+2x}-x\\right)$。",
    "options": [
        {"zh": "$\\infty$", "en": "$\\infty$"}, {"zh": "$0$", "en": "$0$"},
        {"zh": "$\\dfrac12$", "en": "$\\frac12$"}, {"zh": "$1$", "en": "$1$"},
    ],
    "answer": 3, "status": "checked",
    "hint": "$\\infty-\\infty$ 型，分子分母同乘共轭式 $\\sqrt{x^{2}+2x}+x$，分子就变成 $2x$；再把分母里的 $x$ 提出来。",
    "hintEn": "This is $\\infty-\\infty$: multiply by the conjugate $\\sqrt{x^{2}+2x}+x$ over itself; the numerator becomes $2x$, then factor $x$ out of the denominator.",
    "solution": [
        {"label": "有理化", "labelEn": "Rationalise",
         "text": "$\\sqrt{x^{2}+2x}-x=\\dfrac{(x^{2}+2x)-x^{2}}{\\sqrt{x^{2}+2x}+x}=\\dfrac{2x}{x\\sqrt{1+\\frac2x}+x}=\\dfrac{2}{\\sqrt{1+\\frac2x}+1}$。",
         "textEn": "$\\sqrt{x^{2}+2x}-x=\\frac{(x^{2}+2x)-x^{2}}{\\sqrt{x^{2}+2x}+x}=\\frac{2x}{x\\sqrt{1+\\frac2x}+x}=\\frac{2}{\\sqrt{1+\\frac2x}+1}$."},
        {"label": "取极限", "labelEn": "Take the limit",
         "text": "$x\\to\\infty$ 时 $\\dfrac2x\\to0$，故极限 $=\\dfrac{2}{1+1}=1$，选 D。",
         "textEn": "As $x\\to\\infty$, $\\frac2x\\to0$, so the limit is $\\frac{2}{1+1}=1$; option D."},
    ],
})

q.append({
    "no": 18, "label": "18", "page": 3, "topic": "implicit", "marks": "2%",
    "topicZh": "隐函数求二阶导", "topicEn": "Second derivative of an implicit function",
    "en": "If $y^{3}+y=2\\cos x$, find the value of $\\dfrac{d^{2}y}{dx^{2}}$ at the point $(0,1)$.",
    "zh": "若 $y^{3}+y=2\\cos x$，求在点 $(0,1)$ 处 $\\dfrac{d^{2}y}{dx^{2}}$ 的值。",
    "options": [
        {"zh": "$-\\dfrac14$", "en": "$-\\frac14$"}, {"zh": "$-\\dfrac12$", "en": "$-\\frac12$"},
        {"zh": "$\\dfrac14$", "en": "$\\frac14$"}, {"zh": "$\\dfrac12$", "en": "$\\frac12$"},
    ],
    "answer": 1, "status": "checked",
    "hint": "先对两边求一次导得 $(3y^{2}+1)y'=-2\\sin x$，在 $(0,1)$ 处 $y'=0$；再对这个式子整体求导，把 $y'=0$ 一并代入。",
    "hintEn": "Differentiate once: $(3y^{2}+1)y'=-2\\sin x$, and $y'=0$ at $(0,1)$. Differentiate that relation again and substitute $y'=0$.",
    "solution": [
        {"label": "一阶导", "labelEn": "First derivative",
         "text": "两边对 $x$ 求导：$(3y^{2}+1)y'=-2\\sin x$。在 $(0,1)$：$4y'=0\\Rightarrow y'=0$（且 $1+1=2\\cos0$ ✓ 点在曲线上）。",
         "textEn": "Differentiating: $(3y^{2}+1)y'=-2\\sin x$. At $(0,1)$: $4y'=0$, so $y'=0$ (and $1+1=2\\cos0$ ✓, the point lies on the curve)."},
        {"label": "二阶导", "labelEn": "Second derivative",
         "text": "再对 $x$ 求导：$6y(y')^{2}+(3y^{2}+1)y''=-2\\cos x$。代入 $y=1$、$y'=0$：$0+4y''=-2\\Rightarrow y''=-\\dfrac12$，选 B。",
         "textEn": "Differentiate again: $6y(y')^{2}+(3y^{2}+1)y''=-2\\cos x$. With $y=1$, $y'=0$: $0+4y''=-2$, so $y''=-\\frac12$; option B."},
    ],
})

q.append({
    "no": 19, "label": "19", "page": 3, "topic": "integration", "marks": "2%",
    "topicZh": "有理函数的定积分", "topicEn": "Definite integral of a rational function",
    "en": "Find the value of $\\displaystyle\\int_{2}^{3}\\dfrac{3x^{2}-6x-5}{(x+1)(x-1)^{2}}\\,dx$.",
    "zh": "求 $\\displaystyle\\int_{2}^{3}\\dfrac{3x^{2}-6x-5}{(x+1)(x-1)^{2}}\\,dx$ 的值。",
    "options": [
        {"zh": "$\\ln\\dfrac{16}{3}+2$", "en": "$\\ln\\frac{16}{3}+2$"},
        {"zh": "$\\ln\\dfrac{16}{3}-2$", "en": "$\\ln\\frac{16}{3}-2$"},
        {"zh": "$2\\ln2-1$", "en": "$2\\ln2-1$"},
        {"zh": "$2\\ln2+1$", "en": "$2\\ln2+1$"},
    ],
    "answer": 1, "status": "checked",
    "hint": "分母已分解好，直接设 $\\dfrac{A}{x+1}+\\dfrac{B}{x-1}+\\dfrac{C}{(x-1)^{2}}$；用「代特殊值」定 $A$、$C$ 最快，再比较 $x^{2}$ 的系数定 $B$。",
    "hintEn": "The denominator is already factorised: write $\\frac{A}{x+1}+\\frac{B}{x-1}+\\frac{C}{(x-1)^{2}}$. Find $A$ and $C$ by substituting special values, then compare $x^{2}$ coefficients to get $B$.",
    "solution": [
        {"label": "部分分式", "labelEn": "Partial fractions",
         "text": "设 $3x^{2}-6x-5=A(x-1)^{2}+B(x+1)(x-1)+C(x+1)$。令 $x=1$：$-8=2C\\Rightarrow C=-4$；令 $x=-1$：$4=4A\\Rightarrow A=1$；比较 $x^{2}$ 系数：$A+B=3\\Rightarrow B=2$。",
         "textEn": "Write $3x^{2}-6x-5=A(x-1)^{2}+B(x+1)(x-1)+C(x+1)$. At $x=1$: $-8=2C$, so $C=-4$; at $x=-1$: $4=4A$, so $A=1$; comparing $x^{2}$ coefficients, $A+B=3$, so $B=2$."},
        {"label": "原函数", "labelEn": "Antiderivative",
         "text": "$\\dfrac{1}{x+1}+\\dfrac{2}{x-1}-\\dfrac{4}{(x-1)^{2}}$ 的原函数为 $\\ln(x+1)+2\\ln(x-1)+\\dfrac{4}{x-1}$。",
         "textEn": "An antiderivative of $\\frac{1}{x+1}+\\frac{2}{x-1}-\\frac{4}{(x-1)^{2}}$ is $\\ln(x+1)+2\\ln(x-1)+\\frac{4}{x-1}$."},
        {"label": "代入上下限", "labelEn": "Evaluate",
         "text": "$x=3$：$\\ln4+2\\ln2+2$；$x=2$：$\\ln3+0+4$。相减得 $\\ln4+2\\ln2-\\ln3-2=4\\ln2-\\ln3-2=\\ln\\dfrac{16}{3}-2$，选 B。",
         "textEn": "At $x=3$: $\\ln4+2\\ln2+2$; at $x=2$: $\\ln3+0+4$. Subtracting gives $\\ln4+2\\ln2-\\ln3-2=4\\ln2-\\ln3-2=\\ln\\frac{16}{3}-2$; option B."},
    ],
})

q.append({
    "no": 20, "label": "20", "page": 3, "topic": "ode", "marks": "2%",
    "topicZh": "二阶常系数齐次微分方程", "topicEn": "Second-order linear ODE with constant coefficients",
    "en": "Find the general solution of the differential equation $\\dfrac{d^{2}y}{dx^{2}}+6\\dfrac{dy}{dx}+13y=0$.",
    "zh": "求微分方程 $\\dfrac{d^{2}y}{dx^{2}}+6\\dfrac{dy}{dx}+13y=0$ 的通解。",
    "options": [
        {"zh": "$y=(C_{1}+C_{2}x)e^{3x}$", "en": "$y=(C_{1}+C_{2}x)e^{3x}$"},
        {"zh": "$y=C_{1}e^{-3x}+C_{2}e^{2x}$", "en": "$y=C_{1}e^{-3x}+C_{2}e^{2x}$"},
        {"zh": "$y=e^{2x}\\left(C_{1}\\cos3x+C_{2}\\sin3x\\right)$", "en": "$y=e^{2x}\\left(C_{1}\\cos3x+C_{2}\\sin3x\\right)$"},
        {"zh": "$y=e^{-3x}\\left(C_{1}\\cos2x+C_{2}\\sin2x\\right)$", "en": "$y=e^{-3x}\\left(C_{1}\\cos2x+C_{2}\\sin2x\\right)$"},
    ],
    "answer": 3, "status": "checked",
    "hint": "辅助方程 $r^{2}+6r+13=0$ 的判别式 $36-52<0$，得到一对共轭复根 $r=-3\\pm2i$，通解就是 $e^{-3x}(C_{1}\\cos2x+C_{2}\\sin2x)$。",
    "hintEn": "The auxiliary equation $r^{2}+6r+13=0$ has discriminant $36-52<0$, giving conjugate roots $r=-3\\pm2i$; the general solution is $e^{-3x}(C_{1}\\cos2x+C_{2}\\sin2x)$.",
    "solution": [
        {"label": "辅助方程", "labelEn": "Auxiliary equation",
         "text": "$r^{2}+6r+13=0\\Rightarrow r=\\dfrac{-6\\pm\\sqrt{36-52}}{2}=-3\\pm2i$。",
         "textEn": "$r^{2}+6r+13=0$, so $r=\\frac{-6\\pm\\sqrt{36-52}}{2}=-3\\pm2i$."},
        {"label": "通解", "labelEn": "General solution",
         "text": "实部 $-3$、虚部 $2$，故 $y=e^{-3x}\\left(C_{1}\\cos2x+C_{2}\\sin2x\\right)$，选 D。",
         "textEn": "Real part $-3$, imaginary part $2$, so $y=e^{-3x}\\left(C_{1}\\cos2x+C_{2}\\sin2x\\right)$; option D."},
    ],
})

print("MCQ", len(q))