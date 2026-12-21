"""poids des cles selon l'angle horizontal camera/tete, en degres (+ = camera a la gauche de Mira)"""
def poids(angle):
    a=abs(angle);q=min(1,max(0,(a-15)/23));t=q*q*(3-2*q) if a<=38 else max(0,(90-a)/52);p=min(1,max(0,(a-38)/52));l=min(1,t+p)
    P,L=('G','D') if angle>=0 else('D','G')
    return {('Tete','trois_quarts_'+P):t,('Tete','profil_'+P):p,('Aile_'+P,'trois_quarts'):t,('Aile_'+P,'profil'):p,('Sourcil_'+P,'profil'):p,('Sourcil_'+P,'trois_quarts'):t,('Aile_'+L,'lointain'):l,('Sourcil_'+L,'lointain'):l}
def applique(M,CLE,angle):
    """M : pieces ; rend les sommets deformes"""
    W=poids(angle);R={}
    for k,e in M.items():
        v=e[0]
        for nom,c in CLE.get(k,{}).items():
            w=W.get((k,nom),W.get(('Tete',nom),0) if not k.startswith(('Aile_','Sourcil_')) else 0)
            if w:v=v+(c-e[0])*w
        R[k]=v
    return R
