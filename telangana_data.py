districts = [
    "Adilabad", "Bhadradri", "Hyderabad", "Jagtial", "Jangaon",
    "Jayashankar", "Jogulamba", "Kamareddy", "Karimnagar", "Khammam",
    "Komaram Bheem", "Mahabubabad", "Mahabubnagar", "Mancherial",
    "Medak", "Medchal", "Mulugu", "Nagarkurnool", "Nalgonda",
    "Narayanpet", "Nirmal", "Nizamabad", "Peddapalli",
    "Rajanna", "Rangareddy", "Sangareddy", "Siddipet",
    "Suryapet", "Vikarabad", "Wanaparthy", "Warangal Rural",
    "Warangal Urban", "Yadadri"
]

neighbors = {
    "Hyderabad": ["Rangareddy", "Medchal"],
    "Rangareddy": ["Hyderabad", "Medchal", "Vikarabad", "Mahabubnagar"],
    "Medchal": ["Hyderabad", "Rangareddy", "Siddipet"],
    "Karimnagar": ["Jagtial", "Peddapalli", "Rajanna"],
    "Warangal Urban": ["Warangal Rural", "Jangaon"],
    "Nalgonda": ["Suryapet", "Yadadri"]
}