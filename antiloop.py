"""Ejemplo exacto de recurrencia observada frente a recurrencia de estado.

Un oscilador unitario muestreado cada pi/2. Sin motor AntiLoop original,
sin métrica privada, sin aprendizaje, sin archivos internos.
"""
from pathlib import Path
from itertools import combinations
import argparse
import csv
import json


def paso(estado):
    """Evolución exacta durante pi/2 de x''+x=0."""
    x,v=estado
    return (v,-x)


def trayectoria(n=9, inicial=(0,1), stride=1):
    if type(n) is not int or n<1 or type(stride) is not int or stride<1:
        raise ValueError("n y stride deben ser enteros positivos.")
    z=tuple(inicial)
    if len(z)!=2:
        raise ValueError("El estado necesita posición y velocidad.")
    if any(type(x) is not int for x in z):
        raise ValueError("Ejemplo exacto: estado inicial con dos enteros.")
    out=[]
    for i in range(n):
        out.append(z)
        for _ in range(stride%4):
            z=paso(z)
    return out


def distancia_observada2(a,b):
    return (a[0]-b[0])**2


def distancia_estado2(a,b):
    return sum((x-y)**2 for x,y in zip(a,b))


def clasificar(a,b):
    if a==b:
        return "recurrencia_estado"
    if a[0]==b[0]:
        return "colision_proyeccion"
    return "observacion_distinta"


def resumen(estados):
    counts={"recurrencia_estado":0,"colision_proyeccion":0,"observacion_distinta":0}
    for i,j in combinations(range(len(estados)),2):
        counts[clasificar(estados[i],estados[j])]+=1
    return counts


def casos():
    z=trayectoria()
    a,b,c=z[0],z[2],z[4]
    # Comparamos también el siguiente estado para mostrar que la proyección
    # puede ocultar diferencias dinámicas.
    return {
        "muestra": {"paso":"pi/2","n":len(z),"inicial":list(a),
                   "recuento_pares":resumen(z)},
        "colision": {"indices":[0,2],"estados":[list(a),list(b)],
                     "distancia_observada_cuadrada":distancia_observada2(a,b),
                     "distancia_estado_cuadrada":distancia_estado2(a,b),
                     "siguiente_posicion":[paso(a)[0],paso(b)[0]],
                     "clase":clasificar(a,b)},
        "recurrencia_real": {"indices":[0,4],"estados":[list(a),list(c)],
                            "distancia_estado_cuadrada":distancia_estado2(a,c),
                            "clase":clasificar(a,c)},
        "control_muestreo": {"paso":"2*pi","estados":trayectoria(4,stride=4),
                             "recuento_pares":resumen(trayectoria(4,stride=4))},
        "control_equilibrio": {"estados":trayectoria(4,inicial=(0,0)),
                               "recuento_pares":resumen(trayectoria(4,inicial=(0,0)))}
    }


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,default=Path("resultados"))
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    z=trayectoria()
    with (args.out/"trayectoria.csv").open("w",encoding="utf-8",newline="") as f:
        writer=csv.writer(f)
        writer.writerow(["k","t_en_unidades_pi_sobre_2","x","v"])
        writer.writerows((k,k,x,v) for k,(x,v) in enumerate(z))
    s=json.dumps(casos(),ensure_ascii=False,indent=2)+"\n"
    (args.out/"casos.json").write_text(s,encoding="utf-8")
    print(s,end="")


if __name__=="__main__":
    main()
