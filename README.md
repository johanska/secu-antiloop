# SECU–AntiLoop — observación y recurrencia del estado

**Johan Bedoya · Catedral Research**  
Investigación independiente · Sistemas dinámicos  
Versión 0.1.0 · ejemplo reproducible

Estudio cómo distinguir una repetición aparente de una repetición del estado relevante para la dinámica. En este repositorio aíslo un problema elemental: dos instantes pueden producir el mismo valor observado sin corresponder al mismo estado. El ejemplo también incluye recurrencias genuinas, para evitar interpretar toda repetición como un error del sistema.

*English abstract:* A standalone exact-arithmetic Python example illustrates the distinction between observation collisions and state recurrences in a harmonic oscillator. It includes a periodic recurrence, sampling and equilibrium controls. It neither implements nor validates the private AntiLoop system.

## 1. Modelo

Considero un oscilador armónico ideal, en unidades adimensionales:

$$
x''+x=0,\qquad x(t)=\sin t,\qquad v(t)=x'(t)=\cos t.
$$

Defino el estado $z=(x,v)$ y la observación parcial $h(z)=x$. Mi pregunta es si una igualdad de observaciones me permite identificar el estado.

$$
h(z_a)=h(z_b)\not\Rightarrow z_a=z_b.
$$

En $t=0$ y $t=\pi$ obtengo la misma posición, cero, pero las velocidades son opuestas:

$$
z(0)=(0,1),\qquad z(\pi)=(0,-1).
$$

La distancia de posición es cero, mientras que la distancia euclídea entre estados es dos. Empleo una métrica euclídea en estas variables normalizadas solo con fines didácticos; no la adopto como métrica universal.

## 2. Evolución discreta exacta

Para hacer el ejemplo reproducible sin aproximación trigonométrica, muestreo en múltiplos de $\pi/2$. La aplicación de paso exacto es

$$
T(x,v)=(v,-x),\qquad T^4(z)=z.
$$

Con estado inicial $(0,1)$, la trayectoria muestreada comienza así:

| $k$ | $t$ | $x$ | $v$ |
| ---: | --- | ---: | ---: |
| 0 | 0 | 0 | 1 |
| 1 | $\pi/2$ | 1 | 0 |
| 2 | $\pi$ | 0 | -1 |
| 3 | $3\pi/2$ | -1 | 0 |
| 4 | $2\pi$ | 0 | 1 |

La coincidencia parcial en los índices 0 y 2 no se conserva tras aplicar el paso: $h(Tz_0)=1$ y $h(Tz_2)=-1$. En cambio, la igualdad de los estados completos 0 y 4 sí implica la igualdad de los futuros muestreados en este modelo determinista. No implica recuperar su historia real en un sistema arbitrario.

## 3. Clasificación de pares

Para un par de muestras, separo tres categorías mutuamente excluyentes:

- **Recurrencia de estado:** $z_i=z_j$.
- **Colisión de proyección:** $h(z_i)=h(z_j)$ pero $z_i\ne z_j$.
- **Observación distinta:** $h(z_i)\ne h(z_j)$.

Calculo las distancias al cuadrado con enteros:

$$
d_h^2=(x_i-x_j)^2,\qquad d_z^2=(x_i-x_j)^2+(v_i-v_j)^2.
$$

Para nueve estados consecutivos, examino los 36 pares de índices distintos. Obtengo exactamente 6 recurrencias de estado, 6 colisiones de proyección y 24 observaciones distintas. Son conteos de una única trayectoria periódica, no 36 experimentos independientes ni una estimación estadística de rendimiento.

## 4. Controles

| Caso | Resultado comprobable |
| --- | --- |
| Cruces en $t=0,\pi$ | $d_h^2=0$, $d_z^2=4$; la siguiente posición difiere |
| Periodicidad en $t=0,2\pi$ | $d_z^2=0$; el estado completo vuelve |
| Muestreo cada $2\pi$ | Los cuatro estados muestreados coinciden, aun con movimiento entre muestras |
| Equilibrio $(0,0)$ | El estado permanece constante |
| Energía del oscilador | $x^2+v^2$ permanece invariante bajo el mapa $T$ |

El control de muestreo es especialmente importante: no puedo deducir ausencia de dinámica intermedia de estados iguales registrados en instantes discretos. El control de equilibrio muestra otro caso en que la igualdad de los estados es genuina, no un fallo que deba evitarse.

## Reproducción

Solo necesito Python 3, sin dependencias externas:

```bash
python3 antiloop.py
python3 -m unittest -v
```

El programa produce `resultados/trayectoria.csv` y `resultados/casos.json`. Incluyo ambas referencias en `resultados_demo/`. Las diez pruebas verifican la rotación exacta, la conservación de energía, el recuento exhaustivo, las recurrencias y los controles.

## Alcance

Este ejemplo emplea un oscilador convencional sin memoria no local. No demuestra histéresis, irreversibilidad, emergencia de memoria, inteligencia ni eficacia de un producto contra bucles. La igualdad depende de las variables elegidas, de la exactitud de las observaciones y del muestreo. No presupongo que conozco el estado completo de un sistema real.

He escrito este ejemplo autocontenido con asistencia de IA y lo he probado localmente. No reproduce las campañas originales de SECU–AntiLoop, ni incluye su código, métricas o procedimientos reservados. No tiene revisión por pares ni validación científica externa.

**Contacto:** Johan Bedoya · [secu.quan@gmail.com](mailto:secu.quan@gmail.com)

## Publicación relacionada

[SECU–AntiLoop: métricas basadas en ruta de histéresis y memoria direccional](https://zenodo.org/records/19443056). Este ejemplo elemental no reproduce las métricas del manuscrito.

## Licencia

[MIT](LICENSE) para los archivos de este repositorio (código, documentación asociada y resultados generados del ejemplo). Esta licencia no se extiende a manuscritos, modelos, software o datos originales no incluidos, ni modifica las licencias de mis otras publicaciones.

[Más publicaciones en Zenodo](https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Bedoya%2C%20Johan%22&l=list&p=1&s=10&sort=bestmatch).
