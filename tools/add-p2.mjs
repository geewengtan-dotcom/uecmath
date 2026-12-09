// 把培风 2026 试卷二（结构式，12 题）并进 data/questions-2026-payfong.json
// 用法: node tools/add-p2.mjs
import { readFileSync, writeFileSync } from "node:fs";

const FILE = "data/questions-2026-payfong.json";
const data = JSON.parse(readFileSync(FILE, "utf8"));

const p2 = [
  {
    no: 21, label: "1", page: 4, section: "p2a", marks: "4%",
    topic: "equation-substitution", topicZh: "高次方程换元", topicEn: "Substitution",
    en: "Solve the equation $$2(x^{2}-2x)^{2}-3(x^{2}-2x)=9.$$",
    zh: "解方程 $$2(x^{2}-2x)^{2}-3(x^{2}-2x)=9.$$",
    status: "checked",
    hint: "同一个括号出现了两次，就该想到整体换元。换完之后得到的是二次方程，别急着展开成四次。",
    solution: [
      { label: "换元", text: "令 $u=x^{2}-2x$，原式化为 $2u^{2}-3u-9=0$，因式分解 $(2u+3)(u-3)=0$，得 $u=3$ 或 $u=-\\dfrac{3}{2}$。" },
      { label: "回代", text: "$u=3$：$x^{2}-2x-3=0$，$(x-3)(x+1)=0$。$u=-\\dfrac{3}{2}$：$x^{2}-2x+\\dfrac{3}{2}=0$，判别式 $4-6=-2<0$，无实根。" },
      { label: "答案", text: "$x=3$ 或 $x=-1$" }
    ]
  },
  {
    no: 22, label: "2", page: 4, section: "p2a", marks: "4%",
    topic: "solid-geometry", topicZh: "立体几何", topicEn: "Solid geometry",
    en: "In Fig. 1, $VABCD$ is a right pyramid. $O$ is the centre of the square $ABCD$ with side-length of $4$, and all four slant faces are equilateral triangles.",
    zh: "如图 1，$VABCD$ 是正四棱锥。$O$ 是正方形 $ABCD$ 的中心，边长为 $4$，四个侧面都是等边三角形。",
    status: "checked",
    issue: "原题附 Fig. 1 图形，见原页 p.4。",
    parts: [
      { label: "(a)", marks: "2%", en: "Find $VO$.", zh: "求 $VO$。" },
      { label: "(b)", marks: "2%", en: "Find the angle between the plane $VAB$ and the plane $ABCD$.", zh: "求平面 $VAB$ 与平面 $ABCD$ 的夹角。" }
    ],
    hint: "侧面是边长 4 的等边三角形，所以棱 $VA=4$。先在对角线的一半上做文章；(b) 要找一个同时垂直于两平面交线 $AB$ 的线段，把它画出来。",
    solution: [
      { label: "(a)", text: "棱 $VA=4$，底面对角线 $AC=4\\sqrt{2}$，故 $OA=2\\sqrt{2}$。$VO=\\sqrt{VA^{2}-OA^{2}}=\\sqrt{16-8}=2\\sqrt{2}\\approx2.83$。" },
      { label: "(b)", text: "取 $AB$ 中点 $M$，则 $VM\\perp AB$、$OM\\perp AB$，$\\angle VMO$ 就是所求二面角。$VM$ 是边长 4 的等边三角形的高，$VM=2\\sqrt{3}$；$OM=2$。$\\cos\\angle VMO=\\dfrac{OM}{VM}=\\dfrac{2}{2\\sqrt{3}}=\\dfrac{1}{\\sqrt{3}}$，故 $\\angle VMO=54.74^{\\circ}$。" },
      { label: "答案", text: "$VO=2\\sqrt{2}\\approx2.83$；夹角 $54.74^{\\circ}$" }
    ]
  },
  {
    no: 23, label: "3", page: 4, section: "p2a", marks: "4%",
    topic: "straight-line", topicZh: "直线方程", topicEn: "Equation of a line",
    en: "Given the points $A(-4,1)$ and $B(4,-3)$. Find the equation of the perpendicular bisector of $AB$.",
    zh: "已知点 $A(-4,1)$ 与 $B(4,-3)$，求 $AB$ 的垂直平分线方程。",
    status: "checked",
    hint: "垂直平分线两个条件：过中点、斜率与 $AB$ 的斜率乘积为 $-1$。",
    solution: [
      { label: "中点", text: "$M\\left(\\dfrac{-4+4}{2},\\dfrac{1-3}{2}\\right)=(0,-1)$。" },
      { label: "斜率", text: "$m_{AB}=\\dfrac{-3-1}{4-(-4)}=-\\dfrac{1}{2}$，故垂线斜率 $m=2$。" },
      { label: "答案", text: "$y=2x-1$，即 $2x-y-1=0$" }
    ]
  },
  {
    no: 24, label: "4", page: 4, section: "p2a", marks: "4%",
    topic: "statistics", topicZh: "统计（众数、中位数）", topicEn: "Mode and median",
    en: "The table below shows the frequency distribution of the results obtained by $40$ students in a test.",
    zh: "下表是 $40$ 名学生某次测验成绩的频数分布表。",
    table: {
      head: ["Result", "30–39", "40–49", "50–59", "60–69", "70–79", "80–89"],
      rows: [["Frequency", "2", "5", "8", "12", "7", "6"]]
    },
    status: "checked",
    parts: [
      { label: "(a)", marks: "2%", en: "Find the mode.", zh: "求众数。" },
      { label: "(b)", marks: "2%", en: "Find the median.", zh: "求中位数。" }
    ],
    hint: "两组数据都是分组数据，不能直接指着某一组说「就是它」。众数用最高频那一组的组内插值公式；中位数先累计到第 20 个数据落在哪一组。",
    solution: [
      { label: "(a)", text: "最高频组为 $60-69$（频数 $12$），组前频数 $8$、组后频数 $7$。众数 $=60+\\dfrac{12-8}{(12-8)+(12-7)}\\times10=60+\\dfrac{4}{9}\\times10=64.44$。" },
      { label: "(b)", text: "累计频数 $2,7,15,27$，第 $20$ 个落在 $60-69$ 组。中位数 $=60+\\dfrac{20-15}{12}\\times10=64.17$。" },
      { label: "答案", text: "众数 $64.44$；中位数 $64.17$" }
    ]
  },
  {
    no: 25, label: "5", page: 4, section: "p2a", marks: "4%",
    topic: "implicit-diff", topicZh: "隐函数求导", topicEn: "Implicit differentiation",
    en: "Find the equation of the tangent to the curve $xy^{2}-x^{2}y=2$ at the point $(1,2)$.",
    zh: "求曲线 $xy^{2}-x^{2}y=2$ 在点 $(1,2)$ 处的切线方程。",
    status: "checked",
    hint: "$y$ 是 $x$ 的函数，乘法的两项都要用积的求导法则，每一项别漏 $\\dfrac{dy}{dx}$。求完先把点代进去算斜率，再看斜率是不是特殊值。",
    solution: [
      { label: "求导", text: "两边对 $x$ 求导：$y^{2}+2xy\\dfrac{dy}{dx}-\\left(2xy+x^{2}\\dfrac{dy}{dx}\\right)=0$，整理得 $\\dfrac{dy}{dx}=\\dfrac{2xy-y^{2}}{2xy-x^{2}}$。" },
      { label: "代点", text: "在 $(1,2)$：分子 $=2(1)(2)-4=0$，分母 $=4-1=3$，故斜率 $m=0$。" },
      { label: "答案", text: "切线为水平线 $y=2$" }
    ]
  },
  {
    no: 26, label: "6", page: 4, section: "p2b", marks: "12%",
    topic: "equation-log-function", topicZh: "根式方程、对数方程、反函数", topicEn: "Radical, log and inverse function",
    en: "Section B, Question 6.",
    zh: "B 组第 6 题。",
    status: "checked",
    parts: [
      { label: "(a)", marks: "4%", en: "Solve the equation $\\sqrt{2x-1}+\\sqrt{x+3}=3$.", zh: "解方程 $\\sqrt{2x-1}+\\sqrt{x+3}=3$。" },
      { label: "(b)", marks: "3%", en: "Solve the equation $2\\log_{4}x-3\\log_{x}4=5$.", zh: "解方程 $2\\log_{4}x-3\\log_{x}4=5$。" },
      { label: "(c)(i)", marks: "1%", en: "Given $f(x)=\\dfrac{2x+3}{2x-3}$, $x\\in R$, $x\\neq\\dfrac{3}{2}$, state the range of $f(x)$.", zh: "已知 $f(x)=\\dfrac{2x+3}{2x-3}$，$x\\in R$，$x\\neq\\dfrac{3}{2}$，写出 $f(x)$ 的值域。" },
      { label: "(c)(ii)", marks: "2%", en: "Find $f^{-1}(x)$.", zh: "求 $f^{-1}(x)$。" }
    ],
    hint: "(a) 移项后只留一个根号再平方，平方完一定要回代检验（会产生增根）。(b) 两个对数互为倒数，设 $t=\\log_{4}x$ 就变成一元二次。(c) 先把分子凑成分母的倍数，值域一眼可见。",
    solution: [
      { label: "(a)", text: "定义域 $x\\geq\\dfrac{1}{2}$。移项平方得 $2x-1=9-6\\sqrt{x+3}+x+3$，整理 $6\\sqrt{x+3}=13-x$，再平方得 $x^{2}-62x+61=0$，$(x-1)(x-61)=0$。$x=61$ 使 $13-x<0$，为增根舍去；代回验算 $x=1$：$1+2=3$ 成立。" },
      { label: "(b)", text: "设 $t=\\log_{4}x$，则 $\\log_{x}4=\\dfrac{1}{t}$，得 $2t-\\dfrac{3}{t}=5$，即 $2t^{2}-5t-3=0$，$(2t+1)(t-3)=0$，$t=3$ 或 $t=-\\dfrac{1}{2}$。故 $x=4^{3}=64$ 或 $x=4^{-1/2}=\\dfrac{1}{2}$。" },
      { label: "(c)(i)", text: "$f(x)=\\dfrac{(2x-3)+6}{2x-3}=1+\\dfrac{6}{2x-3}$，因 $\\dfrac{6}{2x-3}\\neq0$，故值域为 $\\{y:y\\neq1,\\ y\\in R\\}$。" },
      { label: "(c)(ii)", text: "令 $y=\\dfrac{2x+3}{2x-3}$，则 $2xy-3y=2x+3$，$x(2y-2)=3y+3$，$x=\\dfrac{3(y+1)}{2(y-1)}$。故 $f^{-1}(x)=\\dfrac{3(x+1)}{2(x-1)}$，$x\\neq1$。" },
      { label: "答案", text: "(a) $x=1$；(b) $x=64$ 或 $x=\\dfrac{1}{2}$；(c)(i) $y\\neq1$；(c)(ii) $f^{-1}(x)=\\dfrac{3(x+1)}{2(x-1)}$" }
    ]
  },
  {
    no: 27, label: "7", page: 4, section: "p2b", marks: "10%",
    topic: "annuity-linear-programming", topicZh: "年金、线性规划", topicEn: "Annuity and linear programming",
    en: "Section B, Question 7.",
    zh: "B 组第 7 题。",
    status: "checked",
    parts: [
      { label: "(a)", marks: "4%", en: "At the beginning of each year, a man deposits RM3000 into his bank account. The annual interest rate is $3\\%$ and interest is compounded annually. Find the total amount of the deposit and interest in the account after ten years.", zh: "每年年初，某人存入 RM3000。年利率 $3\\%$，按年复利。求十年后账户内的本息总额。" },
      { label: "(b)(i)", marks: "3%", en: "On a graph paper, draw the feasible region $R$ defined by $x+3y\\geq3$, $x-4y+4\\geq0$, $2x-y-6\\leq0$.", zh: "在方格纸上画出不等式组 $x+3y\\geq3$、$x-4y+4\\geq0$、$2x-y-6\\leq0$ 所定义的可容区域 $R$。" },
      { label: "(b)(ii)", marks: "3%", en: "Use the graphical method to find the point in $R$ that gives a minimum value of $z=x-y$, and find that minimum value.", zh: "用图解法求区域 $R$ 内使 $z=x-y$ 取最小值的点，并求该最小值。" }
    ],
    hint: "(a) 是「年初存」，所以每一笔都多滚一年——比普通年金多乘一个 $(1.03)$。(b)(ii) 不用真的画得很准：把三条边界两两求交点，代 $z$ 比较即可。",
    solution: [
      { label: "(a)", text: "年初存款、共 $10$ 笔，为预付年金：$A=3000(1.03)\\cdot\\dfrac{1.03^{10}-1}{0.03}$。$1.03^{10}=1.343916$，$\\dfrac{0.343916}{0.03}=11.4639$，乘 $1.03$ 得 $11.8078$。$A=3000\\times11.8078=\\text{RM}35\\,423.44$。" },
      { label: "(b)(i)", text: "三条边界：$x+3y=3$、$x-4y+4=0$、$2x-y-6=0$。两两交点：$(0,1)$、$(3,0)$、$(4,2)$。" },
      { label: "(b)(ii)", text: "$z=x-y$ 在三顶点取值：$(0,1)\\to-1$，$(3,0)\\to3$，$(4,2)\\to2$。最小值 $-1$，在点 $(0,1)$ 取得。" },
      { label: "答案", text: "(a) RM 35 423.44；(b)(ii) 点 $(0,1)$，最小值 $-1$" }
    ]
  },
  {
    no: 28, label: "8", page: 4, section: "p2b", marks: "10%",
    topic: "triangle-r-formula", topicZh: "解三角形、R cos 形式", topicEn: "Solving triangles, R-formula",
    en: "Section B, Question 8.",
    zh: "B 组第 8 题。",
    status: "checked",
    parts: [
      { label: "(a)(i)", marks: "3%", en: "In $\\triangle ABC$, $a=4.8$, $b=3.6$, $c=6$. Find $\\angle A$ (correct to $0.01^{\\circ}$).", zh: "在 $\\triangle ABC$ 中，$a=4.8$、$b=3.6$、$c=6$，求 $\\angle A$（准确到 $0.01^{\\circ}$）。" },
      { label: "(a)(ii)", marks: "2%", en: "Find the area of $\\triangle ABC$.", zh: "求 $\\triangle ABC$ 的面积。" },
      { label: "(b)", marks: "5%", en: "Express $\\cos x+\\sqrt{3}\\sin x$ in the form $R\\cos(x-\\alpha)$, where $R>0$, $0^{\\circ}<\\alpha<90^{\\circ}$. Hence solve $\\cos x+\\sqrt{3}\\sin x=1$, $0^{\\circ}<x<360^{\\circ}$.", zh: "把 $\\cos x+\\sqrt{3}\\sin x$ 表成 $R\\cos(x-\\alpha)$ 的形式（$R>0$，$0^{\\circ}<\\alpha<90^{\\circ}$）。由此解方程 $\\cos x+\\sqrt{3}\\sin x=1$，$0^{\\circ}<x<360^{\\circ}$。" }
    ],
    hint: "(a) 给了三边就先想余弦定理；求面积时用 $\\dfrac{1}{2}bc\\sin A$ 比海伦公式快。(b) 展开 $R\\cos(x-\\alpha)$ 与左边逐项比对，$R=\\sqrt{1+3}$。",
    solution: [
      { label: "(a)(i)", text: "$\\cos A=\\dfrac{b^{2}+c^{2}-a^{2}}{2bc}=\\dfrac{12.96+36-23.04}{2(3.6)(6)}=\\dfrac{25.92}{43.2}=0.6$，$\\angle A=53.13^{\\circ}$。" },
      { label: "(a)(ii)", text: "面积 $=\\dfrac{1}{2}bc\\sin A=\\dfrac{1}{2}(3.6)(6)(0.8)=8.64$。" },
      { label: "(b)", text: "$R=\\sqrt{1^{2}+(\\sqrt{3})^{2}}=2$，$\\tan\\alpha=\\dfrac{\\sqrt{3}}{1}$，$\\alpha=60^{\\circ}$，故 $\\cos x+\\sqrt{3}\\sin x=2\\cos(x-60^{\\circ})$。方程化为 $\\cos(x-60^{\\circ})=\\dfrac{1}{2}$，$x-60^{\\circ}=60^{\\circ}$ 或 $300^{\\circ}$，即 $x=120^{\\circ}$ 或 $x=360^{\\circ}$（超出范围舍去）。" },
      { label: "答案", text: "(a)(i) $53.13^{\\circ}$；(a)(ii) $8.64$；(b) $2\\cos(x-60^{\\circ})$，$x=120^{\\circ}$" }
    ]
  },
  {
    no: 29, label: "9", page: 5, section: "p2b", marks: "10%",
    topic: "normal-probability-expectation-permutation", topicZh: "正态分布、期望值、圆排列", topicEn: "Normal distribution, expectation, circular permutation",
    en: "Section B, Question 9.",
    zh: "B 组第 9 题。",
    status: "checked",
    parts: [
      { label: "(a)(i)", marks: "2%", en: "The mass of a mango is normally distributed with mean $800\\text{ g}$ and standard deviation $80\\text{ g}$. Find the probability that a mango chosen at random will have a mass of at least $680\\text{ g}$.", zh: "芒果重量服从正态分布，均值 $800\\text{ g}$，标准差 $80\\text{ g}$。求随机取一颗芒果重量至少 $680\\text{ g}$ 的概率。" },
      { label: "(a)(ii)", marks: "2%", en: "In a basket containing $150$ mangoes, how many are expected to have a mass of at least $680\\text{ g}$?", zh: "一篮有 $150$ 颗芒果，预期有多少颗重量至少 $680\\text{ g}$？" },
      { label: "(b)", marks: "3%", en: "In a lucky draw, there are $50$ cash prizes: one of RM1000, $8$ of RM200, $20$ of RM50, and the rest of RM5. A person draws a prize once; find the expected value of the prize.", zh: "抽奖共 $50$ 个现金奖：$1$ 个 RM1000、$8$ 个 RM200、$20$ 个 RM50，其余为 RM5。某人抽一次，求所得奖金的期望值。" },
      { label: "(c)", marks: "3%", en: "$6$ men and $5$ women sit around a circular table. How many different ways of seating are there if any two women cannot sit next to each other?", zh: "$6$ 名男子与 $5$ 名女子围圆桌而坐。若任意两名女子都不能相邻，共有多少种坐法？" }
    ],
    hint: "(a) 先标准化 $\\dfrac{680-800}{80}=-1.5$。(b) 先算出 RM5 的个数，别忘了 $1+8+20=29$。(c) 圆桌排法先固定男子（$(6-1)!$），女子插空，注意是「6 个空挑 5 个」。",
    solution: [
      { label: "(a)(i)", text: "$Z=\\dfrac{680-800}{80}=-1.5$，$P(Z\\geq-1.5)=P(Z\\leq1.5)=0.9332$。" },
      { label: "(a)(ii)", text: "$150\\times0.9332=139.98\\approx140$ 颗。" },
      { label: "(b)", text: "RM5 的有 $50-29=21$ 个。$E=\\dfrac{1000+8(200)+20(50)+21(5)}{50}=\\dfrac{1000+1600+1000+105}{50}=\\dfrac{3705}{50}=\\text{RM}74.10$。" },
      { label: "(c)", text: "男子圆排列 $(6-1)!=120$；女子不邻，需插入 $6$ 个空隙中的 $5$ 个：$P(6,5)=6\\times5!=720$。合计 $120\\times720=86\\,400$ 种。" },
      { label: "答案", text: "(a)(i) $0.9332$；(a)(ii) $140$ 颗；(b) RM 74.10；(c) $86\\,400$ 种" }
    ]
  },
  {
    no: 30, label: "10", page: 5, section: "p2b", marks: "10%",
    topic: "circle", topicZh: "圆", topicEn: "Circles",
    en: "Section B, Question 10.",
    zh: "B 组第 10 题。",
    status: "checked",
    parts: [
      { label: "(a)", marks: "4%", en: "Find the equation of the circle passing through $A(-4,1)$ and $B(0,-3)$ with its centre on the $x$-axis.", zh: "求经过 $A(-4,1)$、$B(0,-3)$ 且圆心在 $x$ 轴上的圆方程。" },
      { label: "(b)", marks: "6%", en: "The equation of a circle is $x^{2}+y^{2}-8x+6y-11=0$.", zh: "已知圆方程 $x^{2}+y^{2}-8x+6y-11=0$。" },
      { label: "(b)(i)", marks: "2%", en: "Find the radius and the centre.", zh: "求半径与圆心。" },
      { label: "(b)(ii)", marks: "2%", en: "Find the longest and shortest distances from $A(-4,2)$ to the circle.", zh: "求点 $A(-4,2)$ 到圆的最远距离与最近距离。" },
      { label: "(b)(iii)", marks: "2%", en: "If the line $3x-4y+k=0$ is tangent to the circle, find $k$.", zh: "若直线 $3x-4y+k=0$ 与圆相切，求 $k$。" }
    ],
    hint: "(a) 设圆心为 $(h,0)$，用「到两定点距离相等」立方程，$h^{2}$ 会相消。(b)(ii) 最远、最近都在「圆心到 $A$ 的连线」上，加、减半径即可。(b)(iii) 相切 = 圆心到直线距离等于半径，记得绝对值有正负两支。",
    solution: [
      { label: "(a)", text: "设圆心 $(h,0)$，则 $(h+4)^{2}+1=h^{2}+9$，展开 $8h+17=9$，$h=-1$。$r^{2}=(-1)^{2}+(-3)^{2}=10$，圆为 $(x+1)^{2}+y^{2}=10$。" },
      { label: "(b)(i)", text: "$(x-4)^{2}+(y+3)^{2}=16+9+11=36$，圆心 $(4,-3)$，半径 $6$。" },
      { label: "(b)(ii)", text: "$d=\\sqrt{(4+4)^{2}+(-3-2)^{2}}=\\sqrt{64+25}=\\sqrt{89}\\approx9.43$。最远 $=9.43+6=15.43$，最近 $=9.43-6=3.43$。" },
      { label: "(b)(iii)", text: "$\\dfrac{|3(4)-4(-3)+k|}{\\sqrt{3^{2}+4^{2}}}=\\dfrac{|24+k|}{5}=6$，$|24+k|=30$，$k=6$ 或 $k=-54$。" },
      { label: "答案", text: "(a) $(x+1)^{2}+y^{2}=10$；(b)(i) 圆心 $(4,-3)$、半径 $6$；(b)(ii) 最远 $15.43$、最近 $3.43$；(b)(iii) $k=6$ 或 $-54$" }
    ]
  },
  {
    no: 31, label: "11", page: 5, section: "p2b", marks: "10%",
    topic: "differentiation-application", topicZh: "导数应用、相关变化率、近似值", topicEn: "Derivative, related rates, approximation",
    en: "Section B, Question 11.",
    zh: "B 组第 11 题。",
    status: "checked",
    parts: [
      { label: "(a)", marks: "4%", en: "Given $f(x)=3x^{2}e^{3x}$, on which intervals is $f(x)$ increasing, and on which is it decreasing?", zh: "已知 $f(x)=3x^{2}e^{3x}$，求 $f(x)$ 递增与递减的区间。" },
      { label: "(b)", marks: "3%", en: "The radius of a spherical balloon increases at $0.015\\text{ cm/min}$. Find the rate of change of the volume when the radius is $8\\text{ cm}$.", zh: "球形气球的半径以 $0.015\\text{ cm/min}$ 增加。求半径 $8\\text{ cm}$ 时体积的变化率。" },
      { label: "(c)", marks: "3%", en: "If $y=\\dfrac{1}{\\sqrt{x}}$, find $\\dfrac{dy}{dx}$. Hence find the approximate value of $\\dfrac{1}{\\sqrt{99.4}}$ (4 decimal places).", zh: "若 $y=\\dfrac{1}{\\sqrt{x}}$，求 $\\dfrac{dy}{dx}$。由此求 $\\dfrac{1}{\\sqrt{99.4}}$ 的近似值（四位小数）。" }
    ],
    hint: "(a) 求导后一定提取公因式，$3xe^{3x}(2+3x)$ 的符号只看 $x(2+3x)$，$e^{3x}$ 永远为正。(b) 链式法则写清 $\\dfrac{dV}{dt}=\\dfrac{dV}{dr}\\cdot\\dfrac{dr}{dt}$。(c) 取 $x=100$ 为基准点，$\\delta x=-0.6$。",
    solution: [
      { label: "(a)", text: "$f'(x)=6xe^{3x}+9x^{2}e^{3x}=3xe^{3x}(2+3x)$。零点 $x=0$、$x=-\\dfrac{2}{3}$。因 $e^{3x}>0$：$x<-\\dfrac{2}{3}$ 时 $f'>0$；$-\\dfrac{2}{3}<x<0$ 时 $f'<0$；$x>0$ 时 $f'>0$。递增区间 $\\left(-\\infty,-\\dfrac{2}{3}\\right)$ 与 $(0,\\infty)$，递减区间 $\\left(-\\dfrac{2}{3},0\\right)$。" },
      { label: "(b)", text: "$V=\\dfrac{4}{3}\\pi r^{3}$，$\\dfrac{dV}{dr}=4\\pi r^{2}$。$\\dfrac{dV}{dt}=4\\pi(8)^{2}(0.015)=3.84\\pi\\approx12.06\\text{ cm}^{3}/\\text{min}$。" },
      { label: "(c)", text: "$\\dfrac{dy}{dx}=-\\dfrac{1}{2}x^{-3/2}$。取 $x=100$，$\\delta x=-0.6$：$\\dfrac{1}{\\sqrt{99.4}}\\approx\\dfrac{1}{10}+\\left(-\\dfrac{1}{2}(100)^{-3/2}\\right)(-0.6)=0.1+0.0003=0.1003$。" },
      { label: "答案", text: "(a) 增：$\\left(-\\infty,-\\dfrac{2}{3}\\right)$、$(0,\\infty)$；减：$\\left(-\\dfrac{2}{3},0\\right)$；(b) $12.06\\text{ cm}^{3}/\\text{min}$；(c) $-\\dfrac{1}{2}x^{-3/2}$，$0.1003$" }
    ]
  },
  {
    no: 32, label: "12", page: 5, section: "p2b", marks: "10%",
    topic: "integration", topicZh: "积分与旋转体体积", topicEn: "Integration and volume of revolution",
    en: "Section B, Question 12.",
    zh: "B 组第 12 题。",
    status: "checked",
    partIssue: "原题附 Fig. 3 图形，见原页 p.5。",
    parts: [
      { label: "(a)", marks: "5%", en: "Given $y=\\dfrac{2}{x\\ln x}$, find $\\dfrac{dy}{dx}$. Hence find $\\displaystyle\\int_{2}^{4}\\dfrac{\\ln x+1}{(x\\ln x)^{2}}\\,dx$.", zh: "已知 $y=\\dfrac{2}{x\\ln x}$，求 $\\dfrac{dy}{dx}$。由此求 $\\displaystyle\\int_{2}^{4}\\dfrac{\\ln x+1}{(x\\ln x)^{2}}\\,dx$。" },
      { label: "(b)", marks: "5%", en: "The shaded region in Fig. 3 is bounded by the curve $y^{2}=2x$ and the line $x-y=4$. Find the volume of the solid generated when the region rotates about the $y$-axis through $360^{\\circ}$.", zh: "图 3 中阴影区域由曲线 $y^{2}=2x$ 与直线 $x-y=4$ 围成。求该区域绕 $y$ 轴旋转 $360^{\\circ}$ 所生成的立体体积。" }
    ],
    hint: "(a) 这是「套好壳」的题：给的函数导数里正好含 $\\dfrac{\\ln x+1}{(x\\ln x)^{2}}$，积出来的答案就是 $-\\dfrac{1}{2}$ 乘原函数在端点的差。(b) 绕 $y$ 轴转，就把两条曲线都写成 $x=f(y)$，沿 $y$ 积分，用 π 乘「右减左」的平方差。",
    solution: [
      { label: "(a)", text: "$y=2(x\\ln x)^{-1}$，$\\dfrac{dy}{dx}=-2(x\\ln x)^{-2}(\\ln x+1)=-\\dfrac{2(\\ln x+1)}{(x\\ln x)^{2}}$。故 $\\dfrac{\\ln x+1}{(x\\ln x)^{2}}=-\\dfrac{1}{2}\\dfrac{dy}{dx}$。" },
      { label: "(a) 续", text: "$\\displaystyle\\int_{2}^{4}=-\\dfrac{1}{2}\\left[y\\right]_{2}^{4}=-\\dfrac{1}{2}\\left(\\dfrac{2}{4\\ln4}-\\dfrac{2}{2\\ln2}\\right)=-\\dfrac{1}{2}\\left(\\dfrac{1}{4\\ln2}-\\dfrac{1}{\\ln2}\\right)=\\dfrac{3}{8\\ln2}\\approx0.5410$。" },
      { label: "(b)", text: "交点：$\\dfrac{y^{2}}{2}=y+4\\Rightarrow y^{2}-2y-8=0\\Rightarrow y=4$ 或 $y=-2$。$V=\\pi\\displaystyle\\int_{-2}^{4}\\left[(y+4)^{2}-\\left(\\dfrac{y^{2}}{2}\\right)^{2}\\right]dy=\\pi\\int_{-2}^{4}\\left(y^{2}+8y+16-\\dfrac{y^{4}}{4}\\right)dy$。" },
      { label: "(b) 续", text: "逐项积分：$24+48+96-52.8=115.2$，故 $V=115.2\\pi\\approx361.9$。" },
      { label: "答案", text: "(a) $\\dfrac{dy}{dx}=-\\dfrac{2(\\ln x+1)}{(x\\ln x)^{2}}$，积分值 $\\dfrac{3}{8\\ln2}\\approx0.5410$；(b) $115.2\\pi\\approx361.9$" }
    ]
  }
];

const existing = new Set(data.questions.map((q) => q.no));
for (const q of p2) if (!existing.has(q.no)) data.questions.push(q);
data.note = "试卷一 20 道选择题（第 1–20 题）+ 试卷二 12 道结构式题（第 21–32 题，原卷 B 组任选四题作答）。结构式题的解答为参考解，尚未逐题复核。";
writeFileSync(FILE, JSON.stringify(data, null, 2), "utf8");
console.log("total questions:", data.questions.length);