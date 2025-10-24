student_data = {
    "id1" : {
        "name": "Sarah",   
        "class": "V",
        "fav_subjects":"maths, science, english" 
    },
      "id2" : {
        "name": "David",   
        "class": "V",
        "fav_subjects":"maths, science, english" 
    },
      "id3" : {
        "name": "Alex",   
        "class": "V",
        "fav_subjects":"maths, science, english" 
    },
          "id4" : {
        "name": "Rizi",   
        "class": "V",
        "fav_subjects":"maths, science, english" 
    },
}

result = {} 

for key,value in student_data.items():
    if value not in result.values():
        result[key] = value

print(result)


