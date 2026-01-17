weather=(1,0,0,1)
sunny=0
snowy=0
for i in weather:
    if i==1:
        sunny+=1
    else:
        snowy+=1
print("Sunny days:", sunny)
print("Snowy days:", snowy)