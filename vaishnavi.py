import csv

from collections import defaultdict, Counter

dat = []
nam = []

with open('wcvp_names_clean.csv') as csvfile:

    readData = csv.reader(csvfile, delimiter=',')
    i = 0
    for row in readData:
        dat.append([row[0],row[1],row[2]])
        
        i += 1

        #if i == 1000: break


with open('input.csv') as csvfile:
  
    # Return a reader object which will
    # iterate over lines in the given csvfile.
    readCSV = csv.reader(csvfile, delimiter=',')
    i=0
    for row in readCSV:

        #print(i, row[0])
        i += 1
        nam.append(row[0])

        if i == 3: break


output_data = 'out.csv'

with open(output_data, 'w', newline='') as file:
    writer = csv.writer(file)

    ii = 0

    for family in nam:
        ii += 1
        fcnt = 0
        print(ii,'Processing family -> ', family)
        writer.writerow(['____________________________________________'])
        writer.writerow(['For family', family])
        gcnt = 0
        genlist = [[None,0]]
        for fam, gen, spc in dat:
            if family == fam:
                fcnt += 1
                
                if gen not in [row[0] for row in genlist]:
                    genlist.append([gen, 1])
                    gcnt += 1
                    
                else:
                    idx = next((i for i, row in enumerate(genlist) if row[0] == gen), None)

                    genlist[idx][1] += 1


        #print('Total datasets for family', family, 'is', fcnt)
        #print('This family has total of ',len(genlist), ' genera')
        writer.writerow(['Total datasets for family', family, 'is', fcnt])
        writer.writerow(['This family has total of ',len(genlist)-1,gcnt, ' genera'])
        print((['This family has total of ',len(genlist)-1, ' genera']))
        total = sum(row[1] for row in genlist)
        writer.writerow(['This family has total of ',total, ' species'])
        #print('------->>')
        writer.writerow(['---------->>'])
        ik = 0
        for gen, gcount in genlist[1:]:
            ik += 1
            print('Genus', gen, 'has total of ', gcount, ' species')
            #writer.writerow([ik,'. Genus = ', gen, 'has total of ', gcount, ' species'])
   
        writer.writerow(['-------------------------------------'])
print('Processing completed, output written to out.csv') 
print('-------------------------------------')



        