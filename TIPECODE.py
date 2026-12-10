import math
"""Valeures"""
temps=[0.0, 0.1, 0.2, 0.3, 0.4]
x=[1.0, 0.5, 0.0, -0.5, -1.0]
y=[0.0, 0.5, 1.0, 0.5, 0.0]


def main():
    angles = []
    if Ver(x,y,temps):
        return
    angles=Angles(x,y)
    Aff(temps,angles)



"""Verification des tableaux"""
def Ver(x:list[float], y:list[float], temps:list[float]) ->int:
    if (len(x)!=len(y))or(len(x)!=len(temps)):
        print("Il y n'y a pas le meme nombre de valeurs dans chacun de tes tableaux\n")
        return 1
    return 0


"""Calcul de l'angle"""
def Angles(x:list[float], y:list[float]) ->list[float]:
    angles=[]
    for i in range (len(x)):
        angles.append(math.atan2(y[i],x[i]))
    return angles

"""Affichage"""
def Aff(temps:list[float], angles:list[float]) ->None:
    print("temps\t angles(rad)")
    print("-"*25)
    for t,a in zip(temps,angles):
        print(f"{t:.2f}\t{a:.4f}")




