
import matplotlib.pyplot as plt

def unipolar(inp):
    inp1=list(inp)
    inp1.insert(0,0)
    return inp1
    

def polar_nrz_l(inp):
    inp1=list(inp)
    inp1.insert(0,0)
    inp1=[-1 if i==0 else 1 for i in inp1]
    return inp1

def polar_nrz_i(inp):
    inp2=list(inp)
    # Assume preceding bit was HIGH (+1), so we start with high state
    previous_state = 1  # Start assuming previous bit was high
    result = []
    
    for i in range(len(inp2)):
        if inp2[i] == 1:  # Transition on '1' bit
            previous_state = -previous_state  # Invert the state
        # For '0' bit, maintain the same state (no transition)
        result.append(previous_state)
    
    return result
    

def polar_rz(inp):
    inp1=list(inp)
    inp1=[-1 if i==0 else 1 for i in inp1]
    li=[]
    for i in range(len(inp1)):
        li.append(inp1[i])
        li.append(0)
    return li
    

def Biphase_manchester(inp):
    inp1=list(inp)
    li=[]
    for i in range(len(inp1)):
        if inp1[i]==0:
            # For '0': start high, transition to low at mid-bit
            li.append(1)   # First half of bit
            li.append(-1)  # Second half of bit
        elif inp1[i]==1:
            # For '1': start low, transition to high at mid-bit
            li.append(-1)  # First half of bit
            li.append(1)   # Second half of bit
    return li        
    

def Differential_manchester(inp):
    inp1=list(inp)
    li=[]
    # Assume previous bit ended at positive voltage
    previous_end = 1
    
    for i in range(len(inp1)):
        if inp1[i]==0:
            # For '0': transition at start of bit, then mid-bit transition
            current_start = -previous_end  # Transition at bit boundary
            li.append(current_start)       # First half
            li.append(-current_start)      # Second half (mid-bit transition)
            previous_end = -current_start  # End state
        else:  # inp1[i]==1
            # For '1': no transition at start, but always mid-bit transition
            current_start = previous_end   # No transition at bit boundary
            li.append(current_start)       # First half
            li.append(-current_start)      # Second half (mid-bit transition)
            previous_end = -current_start  # End state
                         
    return li                        


def AMI(inp):
    inp1=list(inp)
    inp1.insert(0,0)
    # Assume most recent preceding '1' bit has NEGATIVE voltage
    # So next '1' bit should be POSITIVE (+1)
    next_one_positive = True  # Next '1' will be positive since last was negative
    
    for i in range(len(inp1)):
        if inp1[i] == 1:
            if next_one_positive:
                inp1[i] = 1  # Positive voltage
                next_one_positive = False  # Next '1' will be negative
            else:
                inp1[i] = -1  # Negative voltage
                next_one_positive = True  # Next '1' will be positive
        # '0' bits remain as 0 (zero voltage)
    return inp1


def pseudoternary(inp):
    inp1=list(inp)
    inp1.insert(0,0)
    # Assume most recent preceding '0' bit has NEGATIVE voltage
    # So next '0' bit should be POSITIVE (+1)
    # '1' bits are always 0V (opposite of AMI)
    next_zero_positive = True  # Next '0' will be positive since last was negative
    
    for i in range(len(inp1)):
        if inp1[i] == 0:
            if next_zero_positive:
                inp1[i] = 1  # Positive voltage
                next_zero_positive = False  # Next '0' will be negative
            else:
                inp1[i] = -1  # Negative voltage
                next_zero_positive = True  # Next '0' will be positive
        # '1' bits remain as 0 (zero voltage) - opposite of AMI
        elif inp1[i] == 1:
            inp1[i] = 0
    return inp1


def plotall(li):
    fig, axes = plt.subplots(6, 1, figsize=(12, 12), sharex=True)  # Share x-axis across all subplots
    
    # Create time axis that spans the bit duration (0 to len(li))
    bit_duration = len(li)
    
    # Get all the encoded signals
    nrz_l_signal = polar_nrz_l(li)
    nrzi_signal = polar_nrz_i(li)
    pseudo_signal = pseudoternary(li)
    ami_signal = AMI(li)
    manchester_signal = Biphase_manchester(li)
    diff_manchester_signal = Differential_manchester(li)
    
    # Create appropriate time arrays for each signal
    # For basic signals (same length as input + 1 for initial state)
    time_basic = range(len(nrz_l_signal))
    time_nrzi = range(len(nrzi_signal))  # NRZI has same length as input
    time_manchester = [i/2 for i in range(len(manchester_signal))]  # Manchester has double points
    time_diff_manchester = [i/2 for i in range(len(diff_manchester_signal))]  # Diff Manchester has double points
    
    # NRZ-L
    axes[0].plot(time_basic, nrz_l_signal, color='blue', drawstyle='steps-pre', marker='>')
    axes[0].set_ylabel("NRZ-L")
    axes[0].grid(True, alpha=0.3)
    axes[0].set_xlim(0, bit_duration)
    
    # NRZI
    axes[1].plot(time_nrzi, nrzi_signal, color='green', drawstyle='steps-pre', marker='>')
    axes[1].set_ylabel("NRZI")
    axes[1].grid(True, alpha=0.3)
    axes[1].set_xlim(0, bit_duration)
    
    # Pseudoternary
    axes[2].plot(time_basic, pseudo_signal, color='orange', drawstyle='steps-pre', marker='>')
    axes[2].set_ylabel("Pseudoternary")
    axes[2].grid(True, alpha=0.3)
    axes[2].set_xlim(0, bit_duration)
    
    # Bipolar-AMI
    axes[3].plot(time_basic, ami_signal, color='blue', drawstyle='steps-pre', marker='>')
    axes[3].set_ylabel("Bipolar-AMI")
    axes[3].grid(True, alpha=0.3)
    axes[3].set_xlim(0, bit_duration)
    
    # Manchester
    axes[4].plot(time_manchester, manchester_signal, color='violet', drawstyle='steps-pre', marker='>')
    axes[4].set_ylabel("Manchester")
    axes[4].grid(True, alpha=0.3)
    axes[4].set_xlim(0, bit_duration)
    
    # Differential Manchester
    axes[5].plot(time_diff_manchester, diff_manchester_signal, color='red', drawstyle='steps-pre', marker='>')
    axes[5].set_ylabel("Differential Manchester")
    axes[5].set_xlabel("Bit Time")
    axes[5].grid(True, alpha=0.3)
    axes[5].set_xlim(0, bit_duration)
    
    plt.tight_layout(pad=1.5)  # Add spacing between subplots
    plt.show()

def plotunrz(li):
    plt.ylabel("Unipolar-NRZ")
    plt.plot(unipolar(li),color='red',drawstyle='steps-pre',marker='>')
    plt.show()

def plotpnrzl(li):
    plt.ylabel("P-NRZ-L")
    plt.plot(polar_nrz_l(li),color='blue',drawstyle='steps-pre',marker='>')
    plt.show()
def plotnrzi(li):
    plt.ylabel("P-NRZ-I")
    plt.plot(polar_nrz_i(li),color='green',drawstyle='steps-pre',marker='>')
    plt.show()
def plotprz(li):
    plt.ylabel("Polar-RZ")
    plt.plot(polar_rz(li),color='red',drawstyle='steps-pre',marker='>')
    plt.show()
def plotbman(li):
    plt.ylabel("B_Man")
    plt.plot(Biphase_manchester(li),color='violet',drawstyle='steps-pre',marker='>')
    plt.show()
def plotdifman(li):
    plt.ylabel("Dif_Man")
    plt.plot(Differential_manchester(li),color='red',drawstyle='steps-pre',marker='>')
    plt.show()
def plotami(li):
    plt.ylabel("A-M-I")
    plt.plot(AMI(li),color='blue',drawstyle='steps-pre',marker='>')
    plt.show()

def plotpseudoternary(li):
    plt.ylabel("Pseudoternary")
    plt.plot(pseudoternary(li),color='orange',drawstyle='steps-pre',marker='>')
    plt.show()


    



    
        

if __name__=='__main__':
    print('''

    ================================================================================================
                                                                                                    
    -h/   .ho -hh:  /h. shhhh/    :hhhhy -hh-  /h` `+hddy` :shddy-  +hhhyo-  /h- +hy`  ss  .oyhdhs  
    yM-   oM/ yNmN` mm .Mh        dM`    hmmm` md /Nd-  :`hN/` .NM``Md  -mM. mN `MdMy -Mo sMs.  `:  
   `Md    NN `Ms:Mh-M+ sMdhh-    -Mmhh+ .Mo/Ms:M/`MN`    sM+   `NN +M+   dM.:Ms +M-yM:yM`+Mo :hhd-  
   oM+   /Mo oM- sMmM``Nm        yM-    sM. yMmN .MN`  . yM/  .hM/ mN` .yMo hM. md `mNNy +My   mN`  
   ydddh.sd. yy  `hdo -ddhhh`    ddhhh: hs  `hd+  /hmdho .sdddho. .ddhhho. `dy .d/  :dd-  +hdddh/   
                                                                                                    
                                                                                                    
                                                                                                    
                                                                                                    
                                                                                                    
    `////-  //   :/`                                                                                
    oMo/hM+ oM/`yN/                                                                                 
    NMosNy` `mmmh.                                                                                  
   /Ms.-mM.  oMs                                                                                    
   hMyshmo   dM`                                                                                    
   `...`     ..                                                                                     
                                                                                                    
                                                                                                    
                                                                                                    
                                                                                                    
      ``    `    `           `   `           `             `         ``                             
    +mhyd: yM-  /Mo oMhymm: /Mo oM/  -My   oMMs   oMhhNm: +Mo    `oddyydd                           
    NN/`  `MN:::dM. mN`.yM/ hM. mM:::yM:  sN-Nm   NN`.hM: dM`   `mN- ```                            
    `+dMo +MyooyMh :MdhMm. .Mh :MhoosMm  yM+:dM- /MdhMm. -My    oM+ :yNM:                           
  .+--oMy mN`  sM: hM. sM/ sM: hM.  +M+`dN+++yMo dM. yM/ yM:    :Md/-:Nm                            
  `+os+- `o/   +o  o+  .o/ +o  o+   /o`:o.   `o/ o/  .o: ++      .+oso+.      
  
  =================================================================================================
   ''')
    try:
        print("Enter the size of Encoded Data : ", end='\t')
        size=int(input())
    except:
        print("The size must be an integer value")
        exit()
    l =0
    flag=0
    li=[]
    print("\n =================================================================================================")
    selection=int(input("\n Enter your selection of encoding scheme. Press the following \n 1. Unipolar NRZ \n 2. Polar NRZ-l \n 3. Polar NRZ-I \n 4. Polar RZ \n 5. Manchester \n 6. Differential Manchester \n 7. Alternate Mark Inversion \n 8. Pseudoternary \n 9. All \n============================================================================================== \n Enter your selection : "))
    print("==================================================================================================")
    if(1<=selection<=9):
        print("Select Success")
        print('Enter the binary bits sequnece of length ',size,' bits : \n')
        for i in range(size):
            if((l==0) or (l==1)):
                try:
                    l=int(input())
                    li.append(l)
                except:
                    print("\n Data stream must have only binary values")
            else:
                print("\n Invalid Input")
                flag=1
                break
        if(flag==0):
            if(selection==1):
                plotunrz(li)
            elif(selection==2):
                plotpnrzl(li)
            elif(selection==3):
                plotnrzi(li)
            elif(selection==4):
                plotprz(li)
            elif(selection==5):
                plotbman(li)
            elif(selection==6):
                plotdifman(li)
            elif(selection==7):
                plotami(li)
            elif(selection==8):
                plotpseudoternary(li)
            elif(selection==9):
                plotall(li)
            print("\n Encoding Success")
        else:
            print("\n Enter only binary inputs. Try Again!")
    else:
        print("\n Enter a valid selection")

    





    '''
    
    
    
    print('Enter the binary bits sequnece of length ',size,' bits : \n')
    for i in range(size):
        if(l==0) or (l==1):
            l=int(input())
            li.append(l)
        else:
            print("\n Invalid Input")
            flag=1
            break
if(flag==0):
    print("\n test")
else:
    print("\n Enter only binary inputs. Try Again!")
'''