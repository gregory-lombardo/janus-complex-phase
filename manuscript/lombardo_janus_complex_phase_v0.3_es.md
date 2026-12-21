# Una extensión de fase compleja del modelo Janus

## Depleción de masa negativa, mezcla retrocausal y una prueba SPARC de la ley de escala de la densidad de transición

**Gregory Lombardo**

Investigador independiente

Versión 0.3, 21 de diciembre de 2026

**Estado: hipótesis de trabajo no validada.** Este documento formaliza un modelo efectivo e informa de una primera prueba cuantitativa. No afirma un descubrimiento. La versión de densidad universal formulada a continuación es rechazada por la prueba descrita en su forma bruta; se propone post hoc una ley de escala revisada dependiente del brillo superficial, que requiere validación en una muestra independiente.

## Resumen

El modelo Janus describe dos sectores gravitatorios, uno de masa positiva y otro de masa negativa. Propongo extender esta alternativa discreta a una fase continua $\theta(x,t)$. El sector positivo corresponde a $\theta=0$, el sector negativo a $\theta=\pi$, y la frontera entre ambos cruza $\theta=\pi/2$, asociada formalmente a un factor de masa imaginario. En una aproximación efectiva newtoniana, una galaxia es una laguna de fase en un fondo negativo: la depleción local de masa negativa produce, con respecto al fondo, una densidad efectiva positiva capaz de aplanar una curva de rotación. Para el perfil $\theta(r)=2\arctan(r/R_\theta)$, la densidad efectiva es $\delta\rho_\theta=\rho_c/[1+(r/R_\theta)^2]$, matemáticamente idéntica a un halo pseudoisotérmico con núcleo, con velocidad circular $v_\theta^2=v_\infty^2[1-\arctan(x)/x]$, $x=r/R_\theta$, y $v_\infty^2=4\pi G\rho_cR_\theta^2$. La misma fase controla una mezcla de respuestas retardadas y avanzadas, máxima en la frontera imaginaria $\theta=\pi/2$, sin señalización controlable hacia el pasado. Si $\rho_c$ fuera universal, la relación bariónica de Tully-Fisher implicaría $R_\theta\propto M_b^{1/4}$. Pruebo el modelo en 40 galaxias SPARC de calidad 1, comparando componentes de fase, NFW y Burkert con dos parámetros de halo cada uno bajo seis variantes de análisis. Burkert es el mejor de los tres en 22 de 40 galaxias en la variante de referencia, la fase en 13 y NFW en 5. La fase supera a NFW en 29 de 40 galaxias, pero a Burkert solo en 18 de 40. Para las 34 galaxias cuyo radio de transición está resuelto, la dispersión de $\rho_c$ es de 0.536 dex en torno a una mediana de $0.048\,M_\odot\,\mathrm{pc}^{-3}$: la versión de densidad universal queda por tanto rechazada en su forma bruta. Sin embargo, $\rho_c$ se correlaciona con el brillo superficial efectivo, con pendiente $0.34\pm0.12$ en el espacio log-log. Esto motiva una hipótesis de compresión revisada y post hoc, $\rho_c\approx0.057\,(\mathrm{SBeff}/100)^{1/3}\,M_\odot\,\mathrm{pc}^{-3}$, que predice $R_\theta\propto M_b^{1/4}\mathrm{SBeff}^{-1/6}$ y debe ahora probarse, con preregistro, en las galaxias SPARC restantes.

**Palabras clave:** modelo Janus; masa negativa; curvas de rotación de galaxias; SPARC; halo con núcleo; perfil de Burkert; retrocausalidad; relaciones de escala

## 1. Motivación y posicionamiento

En el modelo Janus de Jean-Pierre Petit, inspirado en la idea del universo gemelo de Andrei Sakharov, la materia positiva y un sector gemelo de masa y energía negativas interactúan gravitatoriamente mediante dos métricas acopladas [1]. En la aproximación newtoniana, las masas del mismo signo se atraen y las masas de signos opuestos se repelen. Las galaxias se sitúan en lagunas del sector negativo, cuya contrapresión contribuiría a su confinamiento y al aplanamiento de sus curvas de rotación externas.

La novedad propuesta aquí no es la masa negativa en sí. Consiste en sustituir la alternativa binaria positivo o negativo por una fase continua,

$$e^{i\theta}=\cos\theta+i\sin\theta. \tag{1}$$

El paso de positivo a negativo se convierte en una rotación de $\pi$, que cruza necesariamente valores imaginarios. La analogía matemática no es evidencia física. Solo se vuelve interesante si la fase tiene una dinámica, produce perfiles calculables y conduce a predicciones refutables.

Tres nociones deben permanecer distintas. Una masa negativa real tiene $m<0$ y $m^2>0$; en el sector Janus se asocia con energía negativa y su propia métrica. Una masa imaginaria, $m=i\mu$, tiene $m^2<0$ y describe formalmente un taquión en relatividad especial; este documento no afirma la existencia de taquiones materiales. La antimateria no se identifica con el sector negativo: el experimento ALPHA-g observó el antihidrógeno cayendo hacia abajo, en el mismo sentido que la materia ordinaria [6].

En el modelo efectivo siguiente, $e^{i\theta}$ no denota una masa observable compleja. Es un factor de orientación para el sector, para su fuente gravitatoria vista desde nuestro sector y para su condición de frontera temporal.

## 2. Hipótesis

**H1. Campo de fase.** Existe un campo escalar de orientación $\theta(x,t)$, definido módulo $2\pi$, cuyos valores estables preferidos son $\theta=0$ y $\theta=\pi$.

**H2. Sectores.** El valor $\theta=0$ describe nuestro sector. El valor $\theta=\pi$ describe el sector gemelo Janus. Los valores intermedios describen regiones de transición, no necesariamente partículas nuevas.

**H3. Laguna gravitatoria.** Una galaxia corresponde a una región donde $\theta$ aumenta gradualmente desde $0$ en el centro hasta $\pi$ en el entorno. Con respecto al fondo negativo, esta laguna produce una perturbación gravitatoria positiva.

**H4. Mezcla temporal.** La fase también controla los pesos relativos de las respuestas retardada y avanzada. El sector positivo está dominado por la respuesta retardada, el sector negativo por la respuesta avanzada en nuestras coordenadas, y la frontera $\theta=\pi/2$ es temporalmente simétrica.

**H5. Ausencia de señalización.** La componente avanzada representa una condición de frontera y correlaciones simétricas en el tiempo. No debe permitir ningún mensaje controlable hacia el pasado. Toda compleción relativista del modelo tendrá que demostrar esta propiedad.

## 3. Formalismo efectivo newtoniano

### 3.1. La fase como ángulo de depleción

La definición más coherente no es una densidad con signo proporcional a $\cos\theta$, sino una fracción de depleción del baño negativo:

$$f_-(\theta)=\frac{1-\cos\theta}{2}=\sin^2\left(\frac{\theta}{2}\right). \tag{2}$$

La densidad negativa presente localmente, en valor absoluto, es

$$|\rho_-(r)|=\rho_c f_-(\theta(r)), \tag{3}$$

donde $\rho_c$ es la densidad del baño lejos de la galaxia. La perturbación positiva con respecto al fondo es por tanto

$$\delta\rho_\theta=\rho_c\left[1-f_-(\theta)\right]=\rho_c\frac{1+\cos\theta}{2}. \tag{4}$$

Así, $\theta=0$ significa una laguna vacía de masa negativa, $\theta=\pi/2$ un baño presente a medias, y $\theta=\pi$ el baño completo. En la aproximación newtoniana, tras sustraer el fondo cosmológico, el potencial efectivo $\Phi$ obedece

$$\nabla^2\Phi=4\pi G\left[\rho_b+\delta\rho_\theta\right], \tag{5}$$

donde $\rho_b$ es la densidad bariónica ordinaria. La ecuación (5) es una ley efectiva local. Todavía no sustituye las ecuaciones bimétricas relativistas del modelo Janus.

### 3.2. Perfil radial de una laguna

Para una galaxia esférica idealizada, adopto

$$\theta(r)=2\arctan\left(\frac{r}{R_\theta}\right), \tag{6}$$

donde $R_\theta$ es el radio de transición. Este perfil satisface $\theta(0)=0$, $\theta(R_\theta)=\pi/2$, y $\theta(r)\to\pi$ cuando $r\to\infty$. Sustituyendo (6) en (4), la densidad de fase efectiva se convierte en

$$\delta\rho_\theta(r)=\frac{\rho_c}{1+(r/R_\theta)^2}. \tag{7}$$

La masa de fase efectiva dentro del radio $r$, con $x=r/R_\theta$, es

$$M_\theta(<r)=4\pi\rho_c R_\theta^3\left[x-\arctan x\right], \tag{8}$$

y la velocidad circular correspondiente es

$$v_\theta^2(r)=\frac{GM_\theta(<r)}{r}=v_\infty^2\left[1-\frac{\arctan x}{x}\right], \tag{9}$$

con

$$v_\infty^2=4\pi G\rho_c R_\theta^2. \tag{10}$$

En el radio imaginario $r=R_\theta$, $v_\theta/v_\infty=\sqrt{1-\pi/4}\simeq0.463$. La velocidad total del modelo es $v_{\mathrm{tot}}^2=v_b^2+v_\theta^2$.

La ecuación (7) debe enunciarse claramente: es matemáticamente idéntica a un halo pseudoisotérmico con núcleo. Las curvas de rotación por sí solas nunca distinguirán por tanto la interpretación de fase de ese halo. Lo que puede distinguirla es la ley de escala de $\rho_c$ y $R_\theta$, la dependencia ambiental y, eventualmente, el acoplamiento a las lentes gravitatorias.

![Modelo de juguete](figures/janus_complexe_rotation.png)

**Figura 1.** Modelo de juguete con $R_\theta=8$ kpc y $v_\infty=170$ km/s. Izquierda: bariones solos, componente de fase sola y total. Derecha: perfil de fase $\theta(r)$ y densidad efectiva normalizada.

### 3.3. Auditoría dinámica: un doble pozo escalar no basta

Un lagrangiano esquemático para $\theta$ sería

$$\mathcal{L}_\theta=-\frac{f_\theta^2}{2}(\partial\theta)^2-V_0\sin^2\theta+\mathcal{L}_{\mathrm{coupling}}. \tag{11}$$

El potencial $V_0\sin^2\theta$ tiene dos mínimos, en $0$ y $\pi$, y una barrera máxima en $\pi/2$. Sin embargo, para el perfil radial adoptado,

$$\nabla^2\theta=\frac{\sin\theta(1+\cos\theta)}{r^2}. \tag{12}$$

Con un campo escalar ordinario y un potencial de doble pozo $U(\theta)=V_0\sin^2\theta$, la ecuación estática sería

$$f_\theta^2\nabla^2\theta-2V_0\sin\theta\cos\theta=0. \tag{13}$$

Para $\theta>\pi/2$, ambos términos del lado izquierdo son positivos: la ecuación no puede satisfacerse. Además, la energía potencial de la cola, proporcional a $\int x^2\sin^2\theta\,dx$ con $x=r/R_\theta$, crece aproximadamente como $4x$ para un corte grande y por tanto diverge sin truncamiento. La masa efectiva encerrada también crece como $M_\theta(<r)\propto r$ a gran radio, lo que requiere un empalme cosmológico o un truncamiento por lagunas vecinas.

Conclusión de la auditoría: $\theta$ debe tratarse por ahora como un parámetro de orden efectivo que describe la depleción del sector negativo, no como un campo escalar fundamental ya derivado de un doble pozo. Su dinámica tendrá que proceder bien de una acción más rica, bien del equilibrio de dos fluidos del modelo Janus. El perfil (6) es un ansatz por derivar, no todavía una solución demostrada.

## 4. Fase y retrocausalidad

Defino los pesos retardado y avanzado mediante

$$w_{\mathrm{ret}}(\theta)=\frac{1+\cos\theta}{2}, \qquad w_{\mathrm{adv}}(\theta)=\frac{1-\cos\theta}{2}. \tag{14}$$

Obsérvese que $w_{\mathrm{adv}}=f_-$ y $w_{\mathrm{ret}}=1-f_-$: los pesos temporales son la propia fracción de depleción. La función de Green efectiva esquemática es

$$G_\theta=w_{\mathrm{ret}}(\theta)G_{\mathrm{ret}}+w_{\mathrm{adv}}(\theta)G_{\mathrm{adv}}. \tag{15}$$

| Fase | Peso retardado | Peso avanzado | Interpretación |
| --- | ---: | ---: | --- |
| $\theta=0$ | 1 | 0 | Flecha local ordinaria |
| $\theta=\pi/2$ | 1/2 | 1/2 | Simetría temporal máxima |
| $\theta=\pi$ | 0 | 1 | Flecha invertida en nuestras coordenadas |

El caso $\theta=\pi/2$ recuerda formalmente la teoría del absorbedor de Wheeler-Feynman, basada en una combinación mitad retardada y mitad avanzada [3]. En la presente hipótesis, esta simetría no es universal: está localizada en las fronteras de fase. La lectura propuesta de la ecuación (1) es entonces: $\cos\theta$ da el signo del sector y la orientación dominante de la flecha local; $\sin\theta$ mide la mezcla entre respuestas retardadas y avanzadas; la mezcla es máxima cuando la fase es imaginaria, en $\theta=\pi/2$.

El sector $\theta=\pi$ no debe entenderse como un lugar donde el tiempo sería anormal para sus propios habitantes. La inversión es relativa a nuestras coordenadas y a nuestra condición de frontera. Una formulación covariante tendrá que especificar cómo se unen las dos flechas locales sin violación observable de la causalidad. Ningún resultado de este documento prueba la componente retrocausal; la prueba SPARC siguiente concierne solo al perfil gravitatorio y a su ley de escala.

## 5. Predicciones y criterios de falsación

### P1. Ley de escala del radio de transición

Si $\rho_c$ es universal, la ecuación (10) da $v_\infty\propto R_\theta$. La relación bariónica de Tully-Fisher da aproximadamente $M_b\propto v_{\mathrm{flat}}^4$ [5]. Si $v_\infty$ sigue la velocidad plana observada, el modelo predice

$$R_\theta\propto M_b^{1/4}. \tag{16}$$

Tres hipótesis de escala deben distinguirse antes del ajuste: radio universal, pendiente $0$ en $\log R_\theta$ frente a $\log M_b$; densidad de fase universal, pendiente $1/4$; aceleración universal $v_\infty^2/R_\theta$, pendiente $1/2$.

### P2. Forma de transición universal

La función $v_\theta(r)/v_\infty$ depende solo de $x=r/R_\theta$. Las curvas ajustadas deben respetar esta forma sin un parámetro de forma adicional por galaxia. Como la forma es la de un halo pseudoisotérmico, el competidor relevante no es solo el perfil NFW con cúspide [8], sino también perfiles con núcleo como Burkert [7].

### P3. Dinámica y lente gravitatoria

El modelo tendrá que especificar, antes del ajuste, cómo se acoplan los fotones al gradiente de $\theta$. Predecirá entonces una relación precisa entre la masa dinámica inferida de las estrellas y el gas y la masa inferida de la lente gravitatoria. Si esta relación es idéntica a la de un halo ordinario en todo observable, la fase será solo una redescripción del halo.

### P4. Efecto ambiental

Si la frontera de fase es impuesta por el entorno negativo, los parámetros $R_\theta$ y $\rho_c$ pueden depender del aislamiento de la galaxia, de su posición en un cúmulo o de la proximidad a un vacío cósmico. Esta dependencia tendrá que predecirse cuantitativamente antes de buscarla en los datos.

### Criterios de abandono

La presente versión debe abandonarse o revisarse profundamente si los ajustes SPARC son sistemáticamente peores que los de un halo estándar con igual número de parámetros; si la ley de escala (16) queda excluida por los datos; si $\rho_c$ debe variar en órdenes de magnitud sin un mecanismo explicativo; si ninguna compleción relativista estable evita el movimiento desbocado y la señalización hacia el pasado; o si la lente gravitatoria contradice el acoplamiento fotónico finalmente retenido. Los problemas de desbocamiento de la masa negativa son clásicos y deben afrontarse explícitamente [2,4].

## 6. Prueba SPARC: métodos

### 6.1. Datos y muestra

Utilizo la base de datos SPARC de modelos de masa de galaxias de disco con fotometría Spitzer y curvas de rotación precisas [5]. La tabla pública de modelos de masa da, para cada radio, la velocidad observada y su incertidumbre y las contribuciones de velocidad del gas, el disco y el bulbo tabuladas para una relación masa-luz de unidad. La tabla de la muestra da la distancia, la inclinación, la luminosidad a 3.6 micras, el radio efectivo y el brillo superficial, la longitud de escala del disco y el brillo superficial central, la masa HI, la velocidad plana y un indicador de calidad, donde 1 denota alta calidad.

La prueba procedió en tres etapas: un piloto de 12 galaxias que abarcaba un amplio rango de masa; una prueba de robustez en las mismas galaxias con todos los puntos; y una ampliación a 40 galaxias de calidad 1. La muestra ampliada consiste en las 10 galaxias piloto de calidad 1 más 30 adiciones de calidad 1 con inclinación de al menos 40 grados, distribuidas por estratos de velocidad plana de 46 a 314 km/s, para 941 puntos de curvas de rotación en total. Dos galaxias piloto de calidad 2, DDO154 y UGCA444, quedan excluidas de la muestra ampliada. La masa bariónica se estima como $M_b=0.5L_{[3.6]}+1.33M_{\mathrm{HI}}$, en unidades de $10^9\,M_\odot$.

Los archivos CSV extraídos por galaxia están incluidos en el repositorio adjunto. Fueron transcritos de las tablas públicas SPARC para este análisis y deberían verificarse frente a las tablas originales antes de cualquier envío a una revista.

### 6.2. Modelos

Para cada galaxia, el modelo ajustado es

$$v_{\mathrm{mod}}^2(r)=V_{\mathrm{gas}}|V_{\mathrm{gas}}|+\Upsilon_{\mathrm{disk}}V_{\mathrm{disk}}^2+\Upsilon_{\mathrm{bul}}V_{\mathrm{bul}}^2+v_{\mathrm{halo}}^2(r), \tag{17}$$

con $\Upsilon_{\mathrm{bul}}=1.4\,\Upsilon_{\mathrm{disk}}$. Se comparan tres componentes de halo de dos parámetros. Fase: ecuación (9), parámetros $R_\theta$ y $v_\infty$. NFW: parámetros $V_{200}$ y concentración $c$, con $R_{200}=V_{200}/0.73$. Burkert: densidad $\rho_0/[(1+r/r_0)(1+(r/r_0)^2)]$, parámetros $r_0$ y una escala de velocidad $v_B$ definida por $v_B^2=2\pi G\rho_0r_0^2$, lo que da $v^2=v_B^2[\ln(1+x)+\tfrac12\ln(1+x^2)-\arctan x]/x$ con $x=r/r_0$.

Los límites de los parámetros son $R_\theta\in[0.03,80]$ kpc, $v_\infty\in[5,600]$ km/s, $V_{200}\in[10,600]$ km/s, $c\in[1,60]$, $r_0\in[0.05,100]$ kpc, y $v_B\in[5,900]$ km/s. Los ajustes utilizan mínimos cuadrados acotados con múltiples arranques en parámetros logarítmicos.

### 6.3. Variantes

Seis variantes prueban la robustez. Referencia: $\Upsilon_{\mathrm{disk}}$ libre con una prior log-normal centrada en 0.5 con anchura de 0.15 dex, todos los puntos, incertidumbres tabuladas. $\Upsilon$ fijo: $\Upsilon_{\mathrm{disk}}=0.5$. $\Upsilon$ libre: sin prior, acotado a $[0.05,1.5]$. Sin el kilopársec interior: puntos con $r<1$ kpc excluidos. Sin los tres primeros puntos: los tres puntos más internos excluidos. Umbral del cinco por ciento: incertidumbres sustituidas por $\sqrt{e_V^2+(0.05V_{\mathrm{obs}})^2}$, teniendo en cuenta sistemáticos como la inclinación que no están incluidos en los errores tabulados.

Las cantidades decisivas, especificadas en la nota de trabajo antes del ajuste, son la calidad del ajuste con igual número de parámetros, la pendiente de $\log R_\theta$ frente a $\log M_b$, y la dispersión de $\rho_c$ derivada de la ecuación (10). El protocolo fue especificado en una nota de trabajo antes de los ajustes, pero no fue prerregistrado externamente con marca temporal; el presente depósito pretende fijar el estado de la hipótesis antes de la prueba con muestra reservada propuesta a continuación.

## 7. Resultados

### 7.1. Piloto y robustez

En el piloto de 12 galaxias, los ajustes de fase fueron competitivos con NFW con igual número de parámetros, con una pendiente de $\log R_\theta$ frente a $\log M_b$ de $0.18\pm0.07$ tras corregir un error de escala de errores jackknife en los informes internos, y una dispersión de $\rho_c$ de unos 0.55 dex. La prueba de robustez, utilizando los 364 puntos de las galaxias piloto y añadiendo el competidor Burkert, mostró que la ventaja sobre NFW era en gran parte un efecto de núcleo: Burkert fue el mejor en 7 de 12 galaxias, la fase en 3 y NFW en 2, mientras que la fase superó a NFW en 9 de 12 y a Burkert en 5 de 12. Esto motivó la ampliación.

### 7.2. Ampliación a 40 galaxias: calidad del ajuste

| Variante | Mejor de los tres (fase/NFW/Burkert) | La fase supera a NFW | La fase supera a Burkert | $\chi^2$ fase | $\chi^2$ Burkert | $\chi^2$ NFW |
| --- | --- | --- | --- | --- | --- | --- |
| Referencia | 13/5/22 | 29/40 | 18/40 | 2421 | 2337 | 3121 |
| $\Upsilon$ fijo | 16/3/21 | 34/40 | 19/40 | 4499 | 5508 | 6479 |
| $\Upsilon$ libre | 13/6/21 | 29/40 | 17/40 | 2405 | 2272 | 3053 |
| Sin $r<1$ kpc | 13/8/19 | 27/40 | 20/40 | 2017 | 1986 | 2365 |
| Sin los tres primeros puntos | 14/8/18 | 25/40 | 21/40 | 1788 | 1711 | 1738 |
| Umbral del 5% | 14/3/23 | 31/40 | 16/40 | 455 | 381 | 1026 |

Los totales de chi-cuadrado solo son comparables dentro de una variante, ya que los cortes y las incertidumbres cambian entre variantes. En la variante de referencia, la mediana del chi-cuadrado reducido es 0.82 para la fase, 0.77 para Burkert y 1.65 para NFW. La mediana de $\Delta\chi^2$ de fase menos Burkert es $+0.4$: casi igualdad para la galaxia típica, con Burkert por delante en total por 84.

Frente a NFW, la fase gana en 29 de 40 galaxias en la variante de referencia. La matización importante es que, tras retirar los tres puntos más internos, la fase sigue ganando en 25 de 40 galaxias con una mediana de $\Delta\chi^2$ de $-0.4$, pero el total se invierte a $+50$ a favor de NFW. La ventaja total sobre NFW se concentra por tanto en las regiones internas, exactamente donde un núcleo supera a una cúspide. Superar a NFW no es evidencia específica de la interpretación de fase.

![Diferencias de chi-cuadrado](figures/expansion_sparc_dchi2.png)

**Figura 2.** $\Delta\chi^2$ por galaxia en la variante de referencia, truncado en $\pm80$. Los valores negativos favorecen a la fase. Rojo: fase menos NFW. Verde: fase menos Burkert.

### 7.3. Densidad de transición: versión universal rechazada

Seis galaxias dan $R_\theta$ por debajo del primer radio medido. Para dos de ellas, NGC5371 y NGC5907, $R_\theta$ colapsa hacia cero y $\rho_c$ se vuelve formalmente enorme, 553 y 33 $M_\odot\,\mathrm{pc}^{-3}$, sin significado físico: el núcleo no está resuelto y solo existe una cota. Excluir los seis casos no resueltos deja 34 galaxias.

Para estas 34 galaxias resueltas, la dispersión de $\rho_c$ es de **0.536 dex**, con mediana $0.048\,M_\odot\,\mathrm{pc}^{-3}$. Este es el valor del piloto, inalterado por la muestra mayor. Sustraer las incertidumbres del perfil en cuadratura deja una dispersión intrínseca de unos 0.40 dex. Ni el tratamiento de $\Upsilon$, ni la estabilidad de $R_\theta$ entre variantes, ni la calidad del ajuste la estrechan materialmente: 0.49 dex con $\Upsilon$ fijo, 0.52 dex para buenos ajustes, 0.49 dex para galaxias de bajo brillo superficial. Según el criterio fijado de antemano, la versión de densidad universal queda rechazada en su forma bruta. A modo de comparación, la densidad central de Burkert $\rho_0$ tiene una dispersión de 0.57 dex en la misma muestra; la no universalidad de la densidad central es genérica aquí en los perfiles con núcleo, pero Burkert no predice universalidad, mientras que el modelo de fase en su forma bruta sí.

### 7.4. Relaciones de escala

En las 34 galaxias resueltas, la pendiente de $\log R_\theta$ frente a $\log M_b$ es $0.12\pm0.06$ en la variante de referencia. Una pendiente de $1/2$ queda firmemente excluida; $1/4$ se sitúa 2.3 sigma por encima de la estimación y $0$ se sitúa 2.2 sigma por debajo. La pendiente depende del tratamiento de $\Upsilon$: con $\Upsilon$ fijo es $0.25\pm0.06$, exactamente la predicción de densidad universal. La ley de escala es por tanto frágil.

El resultado llamativo es la regresión múltiple

$$\log R_\theta = 0.25\log M_b - 0.18\log\mathrm{SBeff} + \mathrm{constant}, \tag{18}$$

con errores de los coeficientes de 0.09 y 0.10. A brillo superficial fijo, se recupera el exponente $1/4$. Coherentemente, $\rho_c$ se correlaciona con el brillo superficial efectivo: pendiente $0.34\pm0.12$ en $\log\rho_c$ frente a $\log\mathrm{SBeff}$, Pearson $r=0.46$, $p=0.007$, en las galaxias resueltas. La correlación sobrevive al añadir $V_{\mathrm{flat}}$ a la regresión, mientras que $V_{\mathrm{flat}}$ no. También hay una anticorrelación con la fracción de gas. La dispersión residual en torno a la relación con el brillo superficial es de 0.48 dex, todavía grande: el brillo superficial explica parte de la variación, no la mayor parte.

Dos invariantes secundarios merecen registrarse. La razón $v_\infty/V_{\mathrm{flat}}$ tiene mediana 1.015 con dispersión de 0.06 dex. La aceleración $v_\infty^2/R_\theta$ tiene mediana $2.2\times10^{-10}$ m/s² con dispersión de 0.36 dex, menos dispersa que $\rho_c$ pero correlacionada con el brillo superficial.

![Relaciones de escala](figures/expansion_sparc_echelle.png)

**Figura 3.** Izquierda: radio de transición frente a masa bariónica para las 34 galaxias resueltas, con líneas de referencia de pendiente 0, 1/4 y 1/2. Derecha: densidad de transición frente a brillo superficial efectivo, con pendiente ajustada 0.34.

## 8. Discusión

### 8.1. Lo que establece la prueba

Tres conclusiones son sólidas dentro del protocolo enunciado. Primero, una componente con núcleo se prefiere fuertemente frente a NFW en la mayoría de estas galaxias, y el perfil de fase comparte esa preferencia porque es un perfil con núcleo. Segundo, Burkert es al menos tan bueno como la fase en conjunto y mejor para la galaxia típica; la forma de fase no tiene ninguna ventaja demostrada sobre un halo estándar con núcleo. Tercero, la predicción bruta de densidad universal fracasa: $\rho_c$ varía intrínsecamente en torno a medio dex, tanto en el piloto como en la ampliación.

### 8.2. Hipótesis revisada: compresión por la densidad superficial bariónica

La dependencia del brillo superficial motiva una hipótesis revisada: la laguna de fase es comprimida por la densidad superficial bariónica, de modo que una galaxia compacta y brillante excava una laguna más densa y pequeña. Cuantitativamente,

$$\rho_c \approx 0.057\left(\frac{\mathrm{SBeff}}{100\,L_\odot\,\mathrm{pc}^{-2}}\right)^{1/3} M_\odot\,\mathrm{pc}^{-3}. \tag{19}$$

Combinado con $v_\infty\propto M_b^{1/4}$ y la ecuación (10), esto predice

$$R_\theta\propto M_b^{1/4}\,\mathrm{SBeff}^{-1/6}, \tag{20}$$

coherente con la regresión múltiple (18). El exponente $1/3$ es post hoc. Debe prerregistrarse y probarse en las galaxias SPARC de calidad 1 restantes no utilizadas aquí. Si la pendiente de $\rho_c$ frente a SBeff allí es compatible con $1/3$ y la dispersión residual se mantiene por debajo de unos 0.5 dex, la versión revisada sobrevive. Si no, $\rho_c$ varía sin una ley simple y la fase se convierte en un halo pseudoisotérmico renombrado.

Falta una derivación física del exponente. Las vías candidatas incluyen el equilibrio de presión entre el baño negativo y el disco bariónico, un equilibrio de depleción en el que la densidad del baño responde al potencial bariónico local, y una dependencia ambiental disfrazada de dependencia del brillo superficial. Estas son distinguibles en principio: el equilibrio de presión predice una relación con la densidad del plano medio del disco más que solo con el brillo superficial luminoso, mientras que un origen ambiental predice residuos correlacionados con el aislamiento a brillo superficial fijo.

### 8.3. Limitaciones

La muestra está estratificada por velocidad plana, no es aleatoria, e incluye las galaxias piloto. Los puntos de las curvas de rotación fueron transcritos de tablas públicas y deben verificarse. Los ajustes suponen simetría esférica para la componente de fase, relación masa-luz bulbo-disco fija, y ningún ajuste de distancia o inclinación. Varias galaxias están mal ajustadas por todos los modelos, en particular ESO563-G021, NGC2403, IC4202, NGC5055 y NGC5033, y los totales son sensibles a ellas. La componente retrocausal no está probada. La compleción relativista, el acoplamiento fotónico, la estabilidad frente al desbocamiento y la derivación del perfil permanecen abiertos. La ley de escala revisada es post hoc y su dispersión residual es grande.

## 9. Conclusión

Extender la alternativa Janus a una fase continua da una imagen efectiva coherente: una galaxia como laguna de depleción en un baño negativo, una frontera imaginaria en $\theta=\pi/2$ donde los pesos retardado y avanzado son iguales, y una componente de curva de rotación calculable. La prueba SPARC muestra que esta componente se comporta como un buen halo con núcleo, no mejor que Burkert, y que su densidad característica no es universal. La pista empírica superviviente es una ley de escala de compresión, $\rho_c\propto\mathrm{SBeff}^{1/3}$, que restaura la ley del radio de transición $M_b^{1/4}$ a brillo superficial fijo. El valor de la hipótesis depende ahora de tres tareas: derivar el perfil de fase en lugar de postularlo, construir una compleción relativista causal, y validar la ley de escala revisada en una muestra independiente y prerregistrada.

## Disponibilidad de datos y código

El repositorio adjunto contiene los archivos CSV extraídos de curvas de rotación SPARC utilizados aquí, las tablas de resultados del piloto, de robustez y de ampliación, las figuras, la nota de trabajo anterior versión 0.2, y el código Python para el análisis de ampliación y la simulación de juguete. Los datos SPARC siguen siendo propiedad de sus autores originales y deben citarse como en la referencia [5].

## Agradecimientos y divulgación

La implementación computacional, la asistencia en la extracción de datos y la preparación del manuscrito fueron asistidas por un sistema de IA en diálogo con el autor. La hipótesis, la decisión de probarla frente a Burkert además de NFW, y la responsabilidad científica de las afirmaciones siguen siendo del autor. Los errores son del autor.

## Referencias

[1] J.-P. Petit, Cosmological bimetric model with interacting positive and negative masses and two different speeds of light, in agreement with the observed acceleration of the Universe, *Modern Physics Letters A* 29, 1450182 (2014).

[2] H. Bondi, Negative mass in general relativity, *Reviews of Modern Physics* 29, 423-428 (1957).

[3] J. A. Wheeler y R. P. Feynman, Interaction with the absorber as the mechanism of radiation, *Reviews of Modern Physics* 17, 157-181 (1945).

[4] J. S. Farnes, A unifying theory of dark energy and dark matter: Negative masses and matter creation within a modified $\Lambda$CDM framework, *Astronomy and Astrophysics* 620, A92 (2018).

[5] F. Lelli, S. S. McGaugh y J. M. Schombert, SPARC: Mass models for 175 disk galaxies with Spitzer photometry and accurate rotation curves, *Astronomical Journal* 152, 157 (2016); F. Lelli et al., One law to rule them all: The radial acceleration relation of galaxies, *Astrophysical Journal* 836, 152 (2017).

[6] ALPHA Collaboration, Observation of the effect of gravity on the motion of antimatter, *Nature* 621, 716-722 (2023).

[7] A. Burkert, The structure of dark matter halos in dwarf galaxies, *Astrophysical Journal Letters* 447, L25-L28 (1995).

[8] J. F. Navarro, C. S. Frenk y S. D. M. White, The structure of cold dark matter halos, *Astrophysical Journal* 462, 563-575 (1996).
