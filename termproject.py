# full adres listesi
try:
    full_address = []
    with open("neighborhoods.txt", "r", encoding="utf-8") as file:
     for line in file:
         area = line.strip().split("->")
         if len(area) >= 2: 
             full_address.append(area)

except FileNotFoundError:
    print("the file does not exist")
except Exception as e:
    print(f"error: {e}")

#ili ile mahalle listesi
m = 0
neighborhoods_with_states = []
for neighborhood in full_address:
    neighborhood = full_address[m][0]
    if   len(neighborhood) > 0:
        neighborhoods_with_states.append(neighborhood)
    else:
        pass
    m = m + 1
  
#ilçe listesi
j = 0
districts = []
for district in full_address:
    district=full_address[j][1]
    j=j+1
    if len(district) >= 1 and district not in districts:
        stripped_district=district.strip()
        districts.append(stripped_district)
    else:
        pass
  
#il listesi
o = 0
splitted_list = []
for iltem in neighborhoods_with_states:
    new_list_element = neighborhoods_with_states [o].split()
    splitted_list.append(new_list_element)
    o=o+1


s = 0
provinces = []
for province in splitted_list:
    province = splitted_list[s][-1]
    s=s+1
    if   len(province) > 1 and province not in provinces:
       provinces.append(province)
    else:
        pass

# ilsiz mahalle adı
neighborhoods_without_states = []
for splitted_element in splitted_list:
    length = len(splitted_element)
    if length == 2:
        neighborhoods_without_states.append(splitted_element[0])
    elif 3 <= length <= 6 and splitted_element[1:length-1] not in provinces:
        neighborhoods_without_states.append(" ".join(splitted_element[0:length-1]))

def search():
    while True:
        choosed_mode = input(
            "1.Search for exact matching neighborhood \n"
            "2.Search for a neighborhood in a partial match\n"
            "please choose a mode (1 or 2): "
        )

        if choosed_mode == "1":
            while True:
                entered_neighborhood = input("please enter the neighborhood name: ")
                entered_neighborhood_upper = entered_neighborhood.replace("i", "İ").upper()
                result = []
                for index in range(len(neighborhoods_without_states)):
                    if neighborhoods_without_states[index] == entered_neighborhood_upper:
                        result.append(full_address[index])
                
                if len(result) > 0:
                    print("Neighborhood(s) found:")
                    for element in result:
                        print(element)
                    break 
                else:
                    print("Neighborhood does not exist. Please try again.")
            break 
            
        elif choosed_mode == "2":
            while True:
                entered_neighborhood = input("please enter the neighborhood name: ")
                entered_neighborhood_upper = entered_neighborhood.replace("i", "İ").upper()
                
                if len(entered_neighborhood_upper) >= 3: 
                    result = []
                    for a in neighborhoods_without_states:
                        if entered_neighborhood_upper in a:
                            index2 = neighborhoods_without_states.index(a)
                            if full_address[index2] not in result:
                             result.append(full_address[index2])
                    
                    if len(result) > 0:
                        for element in result:
                            print(element)
                        break 
                    else:
                        print("Neighborhood does not exist. Please try again.")
                else:
                    print("Please enter a word of 3 characters or more.")
            break 
        else:
            print("Invalid choice. Please choose 1 or 2.")

def listing():
    user_choose=input( 
            "press 1 for List all neighborhoods in a province  \n" 
            "press 2 for List all neighborhoods in a district  \n"
            "your choose:")
    new_full_address=[]
    for g in range(len(full_address)):
        full_address[g].remove(full_address[g][-1])
    for t in full_address:
        new_full_address.append(t)
    if user_choose=="1":
        result=[]
        entered_province = input("please enter the province name:").replace("i","İ" ).upper() 
        for iltem3 in splitted_list:
            if entered_province == iltem3[-1]:
                index=splitted_list.index(iltem3)
                result.append(new_full_address[index]) 

        for i in range(len(result)):
            current_neighborhood_name = result[i][0]
            if current_neighborhood_name:
                first_char = current_neighborhood_name[0] 
                new_first_char = first_char 
                if first_char == "Ç":
                    new_first_char = "C"
                elif first_char == "Ş":
                    new_first_char = "S >> Ş"
                elif first_char == "Ü":
                    new_first_char = "U >> ü"
                elif first_char == "Ö":
                    new_first_char = "O >> ö"
                elif first_char == "İ":
                    new_first_char = "I >> İ"
                new_full_neighborhood_name = new_first_char + current_neighborhood_name[1:]
                result[i][0] = new_full_neighborhood_name
          
        if len(result) > 0 :
            choose=input( 
                "press 1 for Alphabetical ascending order \n" 
                "press 2 for Alphabetical descending order\n"
                "your choose:")
            if choose == "1":
             for element in sorted(result):
              print("/".join(element))
            if choose == "2":
             for element in sorted(result , reverse=True):
              print("/".join(element))   
        else:
            print("province does not exist")


    if user_choose=="2":
     result=[]
     entered_district = input("please enter the district name:")
     entered_district_upper = entered_district.replace("i","İ" ).upper() 
     for u in full_address:
             if entered_district_upper in u[-1] and len(u)>1:
                  result.append(u)  

     for i in range(len(result)):
         current_neighborhood_name = result[i][0]
         if current_neighborhood_name:
             first_char = current_neighborhood_name[0]      

             new_first_char = first_char  
             if first_char == "Ç":
                 new_first_char = "C"
             elif first_char == "Ş":
                 new_first_char = "S >> Ş"
             elif first_char == "Ü":
                 new_first_char = "U >> ü"
             elif first_char == "Ö":
                 new_first_char = "O >> ö"
             elif first_char == "İ":
                 new_first_char = "I >> İ"
             new_full_neighborhood_name = new_first_char + current_neighborhood_name[1:]
             result[i][0] = new_full_neighborhood_name
          
     if len(result) > 0 :
         choose=input( 
             "press 1 for Alphabetical ascending order \n" 
             "press 2 for Alphabetical descending order\n"
             "your choose:")
         if choose == "1":
          for element in sorted(result):
             print("/".join(element))
         if choose == "2":
             for element in sorted(result , reverse=True):
              print("/".join(element))   
     else:
         print("district does not exist")
    else:
        print("please choose 1 or 2")      
def adding():
    j = 0
    districts_with_repetition = []
    for district in full_address:
        district=full_address[j][1]
        j=j+1
        if len(district) >= 1 :
            districts_with_repetition.append(district)
   #  usrer chooses
    while True:
        entered_province=input("please enter the province you want to add to:").replace("i","İ" ).upper() 
        if entered_province  in provinces:
            break
        else:
            print("please enter a valid province")  
    while True:     
        entered_district=input("please enter the disrtict you want to add to:").replace("i","İ" ).upper()
        if entered_district in districts:
            break 
        else:
            print("please enter a valid district") 
    while True:     
        user_neighborhood=input("please enter the neighborhood that you want to add:" ).replace("i","İ" ).upper() 
        if len(user_neighborhood) > 1:
            break
        else:
            print("please enter 2 char or more at least" )
   
 
    result=[]
    for iltem in splitted_list:
        if entered_province in iltem :
            index = splitted_list.index(iltem) 
            if entered_district in districts_with_repetition[index]:
                result.append(full_address[index])

    
    if  user_neighborhood not in neighborhoods_without_states:
        user_list=[user_neighborhood + " " + entered_province + " ",entered_district,result[-1][-1]]    
        result.append(user_list)
        full_address.append(user_list)
        print(result)
    else:
        print("this neighborhood is already in the list ")

def delete():
    j = 0
    districts_with_repetition = []
    for district in full_address:
        district=full_address[j][1]
        j=j+1
        if len(district) >= 1 :
            districts_with_repetition.append(district)
 #  usrer chooses
    while True:
        entered_province = input("please enter the province:").replace("i","İ" ).upper() 
        if entered_province  in provinces:
            break
        else:
            print("please enter a valid province")  
    while True:     
        entered_district=input("please enter the district:").replace("i","İ" ).upper()
        if entered_district in districts:
            break 
        else:
            print("please enter a valid district") 
    while True:     
        user_neighborhood = input("please enter the neighborhood that you want to add:" ).replace("i","İ" ).upper() 
        if len(user_neighborhood) > 1:
            break
        else:
            print("please enter 2 char or more at least" )
   
 # list of all neighborhood in this district
    result = []
    for iltem in splitted_list:
        if entered_province in iltem :
            index = splitted_list.index(iltem) 
            if entered_district in districts_with_repetition[index]:
                result.append(full_address[index])
                
 #delete entered neighborhood from list  
    for r in result:  
        if  user_neighborhood  in r[0]:
            result.remove(r)
    print(result)
 
def main():
 while True: 
  user_choose=input( 
  "press 1 for searching  \n" 
  "press 2 for listing  \n"
  "press 3 for adding  \n"
  "press 4 for deleting  \n"
  "your choose:")
  if user_choose=="1":
    search()
    break
  elif user_choose=="2":
   listing() 
   break
  elif user_choose=="3":
    adding()  
    break 
  elif user_choose=="4":
    delete()  
    break 
  else:
    print("invalid choose,try again")    
 
main()
