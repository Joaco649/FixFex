Abajo se listan los outputs de casos probados donde el programa funcionó correctamente y la version respectiva:


v1.0
------------------
Caso 1
Ingresa una ecuacion valida (si no ingresas = se asume que la expresion esta igualada a 0): F = m * a
Parsing normal
Ecuacion entregada:
F = a*m
Ingresa el VALOR asociado a la variable a: 9.8
Ingresa el ERROR asociado a la variable a: 0.05
Ingresa el VALOR asociado a la variable m: 2
Ingresa el ERROR asociado a la variable m: 0.1
Ingresa el VALOR asociado a la variable F: 0
Ingresa el ERROR asociado a la variable F: 0
Indica la variable a la que quieres calcular el error propagado: F
Ecuacion despejada:
F = a⋅m
Latex para copiar y pegar: F = a m
Se han obtenido los siguientes valores para F:
Valor principal: 19.6000000000000
Error calculado: 0.985088828481980
Resultado final: F = 19.6000000000000 ± 0.985088828481980
Latex para copiar y pegar: F = 19.6000000000000 \pm 0.985088828481980
Presione una tecla para continuar . . .

Caso 2
Ingresa una ecuacion valida (si no ingresas = se asume que la expresion esta igualada a 0): w = integrate(k*x, x)
Parsing normal
Ecuacion entregada:
       2
    k⋅x
w = ────
     2
Ingresa el VALOR asociado a la variable x: 3
Ingresa el ERROR asociado a la variable x: 0.05
Ingresa el VALOR asociado a la variable k: 5
Ingresa el ERROR asociado a la variable k: 0.1
Ingresa el VALOR asociado a la variable w: 0
Ingresa el ERROR asociado a la variable w: 0
Indica la variable a la que quieres calcular el error propagado: w
Ecuacion despejada:
       2
    k⋅x
w = ────
     2
Latex para copiar y pegar: w = \frac{k x^{2}}{2}
Se han obtenido los siguientes valores para w:
Valor principal: 22.5000000000000
Error calculado: 0.874642784226795
Resultado final: w = 22.5000000000000 ± 0.874642784226795
Latex para copiar y pegar: w = 22.5000000000000 \pm 0.874642784226795
Presione una tecla para continuar . . .

Caso 3
Ingresa una ecuacion valida (si no ingresas = se asume que la expresion esta igualada a 0): v = diff(x**3 + 2*x, x)
Parsing normal
Ecuacion entregada:
       2
v = 3⋅x  + 2
Ingresa el VALOR asociado a la variable x: 2
Ingresa el ERROR asociado a la variable x: 0.1
Ingresa el VALOR asociado a la variable v: 0
Ingresa el ERROR asociado a la variable v: 0
Indica la variable a la que quieres calcular el error propagado: v
Ecuacion despejada:
       2
v = 3⋅x  + 2
Latex para copiar y pegar: v = 3 x^{2} + 2
Se han obtenido los siguientes valores para v:
Valor principal: 14.0000000000000
Error calculado: 1.20000000000000
Resultado final: v = 14.0000000000000 ± 1.20000000000000
Latex para copiar y pegar: v = 14.0000000000000 \pm 1.20000000000000
Presione una tecla para continuar . . .

Caso 4
Ingresa una ecuacion valida (si no ingresas = se asume que la expresion esta igualada a 0): y = sin(theta)**2 + cos(theta)**2
Parsing normal
Ecuacion entregada:
       2         2
y = sin (θ) + cos (θ)
Ingresa el VALOR asociado a la variable theta: 0.5
Ingresa el ERROR asociado a la variable theta: 0.1
Ingresa el VALOR asociado a la variable y: 0
Ingresa el ERROR asociado a la variable y: 0
Indica la variable a la que quieres calcular el error propagado: y
Ecuacion despejada:
y = 1
Latex para copiar y pegar: y = 1
Se han obtenido los siguientes valores para y:
Valor principal: 1.00000000000000
Error calculado: 0
Resultado final: y = 1.00000000000000 ± 0
Latex para copiar y pegar: y = 1.00000000000000 \pm 0
Presione una tecla para continuar . . .

Caso 5
Ingresa una ecuacion valida (si no ingresas = se asume que la expresion esta igualada a 0): v_f = v_i + a \cdot t
Parsing LATEX
Ecuacion entregada:
v_{f} = a⋅t + v_{i}
Ingresa el VALOR asociado a la variable a: 2
Ingresa el ERROR asociado a la variable a: 0.1
Ingresa el VALOR asociado a la variable v_{i}: 5
Ingresa el ERROR asociado a la variable v_{i}: 0.2
Ingresa el VALOR asociado a la variable t: 3
Ingresa el ERROR asociado a la variable t: 0.05
Ingresa el VALOR asociado a la variable v_{f}: 0
Ingresa el ERROR asociado a la variable v_{f}: 0
Indica la variable a la que quieres calcular el error propagado: v_{f}
Ecuacion despejada:
v_{f} = a⋅t + v_{i}
Latex para copiar y pegar: v_{f} = a t + v_{i}
Se han obtenido los siguientes valores para v_{f}:
Valor principal: 11.0000000000000
Error calculado: 0.374165738677394
Resultado final: v_{f} = 11.0000000000000 ± 0.374165738677394
Latex para copiar y pegar: v_{f} = 11.0000000000000 \pm 0.374165738677394
Presione una tecla para continuar . . .

Caso 6
Ingresa una ecuacion valida (si no ingresas = se asume que la expresion esta igualada a 0): E_k = \frac{1}{2} \cdot m \cdot v^2
Parsing LATEX
Ecuacion entregada:
         2 m
E_{k} = v ⋅─
           2
Ingresa el VALOR asociado a la variable E_{k}: 0
Ingresa el ERROR asociado a la variable E_{k}: 0
Ingresa el VALOR asociado a la variable v: 20
Ingresa el ERROR asociado a la variable v: 0.5
Ingresa el VALOR asociado a la variable m: 1500
Ingresa el ERROR asociado a la variable m: 5
Indica la variable a la que quieres calcular el error propagado: E_{k}
Ecuacion despejada:
           2
        m⋅v
E_{k} = ────
         2
Latex para copiar y pegar: E_{k} = \frac{m v^{2}}{2}
Se han obtenido los siguientes valores para E_{k}:
Valor principal: 300000.000000000
Error calculado: 15033.2963783729
Resultado final: E_{k} = 300000.000000000 ± 15033.2963783729
Latex para copiar y pegar: E_{k} = 300000.000000000 \pm 15033.2963783729
Presione una tecla para continuar . . .

Caso 7
Ingresa una ecuacion valida (si no ingresas = se asume que la expresion esta igualada a 0): x = A \cdot \sin(\omega \cdot t)
Parsing LATEX
Ecuacion entregada:
x = A⋅sin(ω⋅t)
Ingresa el VALOR asociado a la variable x: 0
Ingresa el ERROR asociado a la variable x: 0
Ingresa el VALOR asociado a la variable A: 2
Ingresa el ERROR asociado a la variable A: 0.05
Ingresa el VALOR asociado a la variable t: 1
Ingresa el ERROR asociado a la variable t: 0.02
Ingresa el VALOR asociado a la variable omega: 3
Ingresa el ERROR asociado a la variable omega: 0.1
Indica la variable a la que quieres calcular el error propagado: x
Ecuacion despejada:
x = A⋅sin(ω⋅t)
Latex para copiar y pegar: x = A \sin{\left(\omega t \right)}
Se han obtenido los siguientes valores para x:
Valor principal: 0.282240016119734
Error calculado: 0.231011729006510
Resultado final: x = 0.282240016119734 ± 0.231011729006510
Latex para copiar y pegar: x = 0.282240016119734 \pm 0.231011729006510
Presione una tecla para continuar . . .

Caso 8
Ingresa una ecuacion valida (si no ingresas = se asume que la expresion esta igualada a 0): k = \int x^2 dx
Parsing LATEX
Ecuacion entregada:
    ⌠
    ⎮  2
k = ⎮ x  dx
    ⌡
Ingresa el VALOR asociado a la variable k: 0
Ingresa el ERROR asociado a la variable k: 0
Ingresa el VALOR asociado a la variable x: 4
Ingresa el ERROR asociado a la variable x: 0.2
Indica la variable a la que quieres calcular el error propagado: k
Ecuacion despejada:
     3
    x
k = ──
    3
Latex para copiar y pegar: k = \frac{x^{3}}{3}
Se han obtenido los siguientes valores para k:
Valor principal: 21.3333333333333
Error calculado: 3.20000000000000
Resultado final: k = 21.3333333333333 ± 3.20000000000000
Latex para copiar y pegar: k = 21.3333333333333 \pm 3.20000000000000
Presione una tecla para continuar . . .


Caso 9
Ingresa una ecuacion valida (si no ingresas = se asume que la expresion esta igualada a 0): w = integrate(c*x2, (x, 0, 2))
Parsing normal
Ecuacion entregada:
8⋅c
w = ───
3
Ingresa el VALOR asociado a la variable c: 3
Ingresa el ERROR asociado a la variable c: 0.1
Ingresa el VALOR asociado a la variable w: 0
Ingresa el ERROR asociado a la variable w: 0
Indica la variable a la que quieres calcular el error propagado: w
Ecuacion despejada:
8⋅c
w = ───
3
Latex para copiar y pegar: w = \frac{8 c}{3}
Se han obtenido los siguientes valores para w:
Valor principal: 8.00000000000000
Error calculado: 0.266666666666667
Resultado final: w = 8.00000000000000 ± 0.266666666666667
Latex para copiar y pegar: w = 8.00000000000000 \pm 0.266666666666667
Presione una tecla para continuar . . .

Caso 10
Ingresa una ecuacion valida (si no ingresas = se asume que la expresion esta igualada a 0): a = diff(x4, x, 2)
Parsing normal
Ecuacion entregada:
2
a = 12⋅x
Ingresa el VALOR asociado a la variable a: 0
Ingresa el ERROR asociado a la variable a: 0
Ingresa el VALOR asociado a la variable x: 2
Ingresa el ERROR asociado a la variable x: 0.05
Indica la variable a la que quieres calcular el error propagado: a
Ecuacion despejada:
2
a = 12⋅x
Latex para copiar y pegar: a = 12 x^{2}
Se han obtenido los siguientes valores para a:
Valor principal: 48.0000000000000
Error calculado: 2.40000000000000
Resultado final: a = 48.0000000000000 ± 2.40000000000000
Latex para copiar y pegar: a = 48.0000000000000 \pm 2.40000000000000
Presione una tecla para continuar . . .

Caso 11
Ingresa una ecuacion valida (si no ingresas = se asume que la expresion esta igualada a 0): p = diff(x2*y3, x)
Parsing normal
Ecuacion entregada:
3
p = 2⋅x⋅y
Ingresa el VALOR asociado a la variable y: 1
Ingresa el ERROR asociado a la variable y: 0.05
Ingresa el VALOR asociado a la variable x: 2
Ingresa el ERROR asociado a la variable x: 0.1
Ingresa el VALOR asociado a la variable p: 0
Ingresa el ERROR asociado a la variable p: 0
Indica la variable a la que quieres calcular el error propagado: p
Ecuacion despejada:
3
p = 2⋅x⋅y
Latex para copiar y pegar: p = 2 x y^{3}
Se han obtenido los siguientes valores para p:
Valor principal: 4.00000000000000
Error calculado: 0.632455532033676
Resultado final: p = 4.00000000000000 ± 0.632455532033676
Latex para copiar y pegar: p = 4.00000000000000 \pm 0.632455532033676
Presione una tecla para continuar . . .

Caso 12
Ingresa una ecuacion valida (si no ingresas = se asume que la expresion esta igualada a 0): q = \int_{0}^{3} k \cdot x^2 dx
Parsing LATEX
Ecuacion entregada:
3
⌠
⎮    2
q = ⎮ k⋅x  dx
⌡
0
Ingresa el VALOR asociado a la variable q: 0
Ingresa el ERROR asociado a la variable q: 0
Ingresa el VALOR asociado a la variable k: 2
Ingresa el ERROR asociado a la variable k: 0.1
Indica la variable a la que quieres calcular el error propagado: q
Ecuacion despejada:
q = 9⋅k
Latex para copiar y pegar: q = 9 k
Se han obtenido los siguientes valores para q:
Valor principal: 18.0000000000000
Error calculado: 0.900000000000000
Resultado final: q = 18.0000000000000 ± 0.900000000000000
Latex para copiar y pegar: q = 18.0000000000000 \pm 0.900000000000000
Presione una tecla para continuar . . .

Caso 13
Ingresa una ecuacion valida (si no ingresas = se asume que la expresion esta igualada a 0): g = \frac{d}{dx} (a \cdot x^3)
Parsing LATEX
Ecuacion entregada:
∂ ⎛   3⎞
g = ──⎝a⋅x ⎠
∂x
Ingresa el VALOR asociado a la variable x: 3
Ingresa el ERROR asociado a la variable x: 0.1
Ingresa el VALOR asociado a la variable g: 0
Ingresa el ERROR asociado a la variable g: 0
Ingresa el VALOR asociado a la variable a: 2
Ingresa el ERROR asociado a la variable a: 0.05
Indica la variable a la que quieres calcular el error propagado: g
Ecuacion despejada:
2
g = 3⋅a⋅x
Latex para copiar y pegar: g = 3 a x^{2}
Se han obtenido los siguientes valores para g:
Valor principal: 54.0000000000000
Error calculado: 3.84480168539289
Resultado final: g = 54.0000000000000 ± 3.84480168539289
Latex para copiar y pegar: g = 54.0000000000000 \pm 3.84480168539289
Presione una tecla para continuar . . .

Caso 14
Ingresa una ecuacion valida (si no ingresas = se asume que la expresion esta igualada a 0): p = \frac{\partial}{\partial x} (x^2 \cdot y^3)
Parsing LATEX
Ecuacion entregada:
∂ ⎛ 2  3⎞
p = ──⎝x ⋅y ⎠
∂x
Ingresa el VALOR asociado a la variable p: 0
Ingresa el ERROR asociado a la variable p: 0
Ingresa el VALOR asociado a la variable x: 1
Ingresa el ERROR asociado a la variable x: 0.02
Ingresa el VALOR asociado a la variable y: 2
Ingresa el ERROR asociado a la variable y: 0.1
Indica la variable a la que quieres calcular el error propagado: p
Ecuacion despejada:
3
p = 2⋅x⋅y
Latex para copiar y pegar: p = 2 x y^{3}
Se han obtenido los siguientes valores para p:
Valor principal: 16.0000000000000
Error calculado: 2.42123935206745
Resultado final: p = 16.0000000000000 ± 2.42123935206745
Latex para copiar y pegar: p = 16.0000000000000 \pm 2.42123935206745
Presione una tecla para continuar . . .

Caso 15
Ingresa una ecuacion valida (si no ingresas = se asume que la expresion esta igualada a 0): V = pi * (r ** 2) * h
Parsing normal
Ecuacion entregada:
         2
V = π⋅h⋅r
Ingresa el VALOR asociado a la variable h: 5
Ingresa el ERROR asociado a la variable h: 0.2
Ingresa el VALOR asociado a la variable r: 2
Ingresa el ERROR asociado a la variable r: 0.1
Ingresa el VALOR asociado a la variable V: 0
Ingresa el ERROR asociado a la variable V: 0
Indica la variable a la que quieres calcular el error propagado: V
Ecuacion despejada:
         2
V = π⋅h⋅r
Latex para copiar y pegar: V = \pi h r^{2}
Se han obtenido los siguientes valores para V:
Valor principal: 62.8318530717959
Error calculado: 6.76719767858562
Resultado final: V = 62.8318530717959 ± 6.76719767858562
Latex para copiar y pegar: V = 62.8318530717959 \pm 6.76719767858562
Presione una tecla para continuar . . .


v1.1
------------------------

