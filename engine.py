import numpy as np
## Assume initial conditions and potentials
## Leap frog method, numerical force
## state has [[r,v]], mass, then state_=[[r,v,a]]

def run(state,mass,t,delt=0.1):
    motion=[state]
    for step in range(int(t/delt)):
        state_=motion[-1]  ## previous state=[r,v,a]
        state_new=[]  ## New state
        r_new=[]
        v_half=[]

        if step==0:
            state_dummy=[] ## to have [r,v,a]
            for index, coord in enumerate(motion[-1]):  ## coord=[r,v]
                F=np.array([0.0,0.0,0.0])
                for index_, coord_ in enumerate(motion[-1]):
                    if index_!=index:
                        e=1e-9
                        r=(coord[0]-coord_[0])
                        F+= -mass[index]*mass[index_]*r/((np.linalg.norm(coord[0]-coord_[0]))**2+e*2)**(3/2) #update force
                state_dummy.append(np.array(state_[index].tolist()+[F/mass[index]])) ## motion =[r,v,a]
            state_=np.array(state_dummy)
            motion=[state_]
        for index, coord in enumerate(state_):  ## coord=[r,v,a]
                v_=coord[1]+coord[2]*delt/2
                v_half.append(v_)
                r_new.append(coord[0]+v_*delt)

        for index, coord in enumerate(state_):
                F=np.array([0.0,0.0,0.0])
                for index_, coord_ in enumerate(state_):
                    if index_!=index:
                        e=1e-9
                        r=(r_new[index]-r_new[index_])
                        F+= -mass[index]*mass[index_]*r/(np.linalg.norm(r_new[index]-r_new[index_])**2+e**2)**(3/2) #update force using r_new
                a=F/mass[index]
                
                state_new.append(np.array([r_new[index],v_half[index]+a*delt/2,a]))  ## leap frog complete
        motion.append(np.array(state_new))
    return(np.array(motion))
print()


