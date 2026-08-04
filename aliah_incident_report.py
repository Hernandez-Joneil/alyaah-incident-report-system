# def submit_report(name, typee, prio, desc, evi, reports):
#         name == "name"
#         typee == "typee"
#         prio == "prio"
#         desc == "desc"
#         evi == "evi"

#         name = input("Enter reporter name: ").lower()
#         typee = input("Enter incident type (lost id/ room issue/ lab equipment/ bullying): ").lower()
#         prio = input("Enter priority (low/ medium/ high): ").lower()
#         desc = input("Enter incident description: ").lower()
#         evi = input("Is there evidence attached? (yes/no): ").lower()

switchh = True
while(switchh):
        reports = {
                                                        "name" : name,
                                                        "type" : typee,
                                                        "priority" : prio,
                                                        "Description" : desc,
                                                        "Have evidence" : evi
                                                }
        print(" === STUDENT INCIDENT REPORT MANAGEMENT SYSTEM === ")
        print("1. Submit a new report") 
        print("2. Review all submitted reports")
        print("3. Update report status") 
        print("4. Count reports by status") 
        print("5. Exit ")
        choose = input("CHOOSE: ").lower()
        match(choose):
                case "1":
                        print("submit report")
                        name = input("Enter reporter name: ").lower()
                        typee = input("Enter incident type (lost id/ room issue/ lab equipment/ bullying): ").lower()
                        prio = input("Enter priority (low/ medium/ high): ").lower()
                        desc = input("Enter incident description: ").lower()
                        evi = input("Is there evidence attached? (yes/no): ").lower()
                        print(reports)
                        break
                case "2":
                        print("review")
                        print(reports)
                        break
                case "3":
                        print("update")
                        break
                case "4":
                        print("count")
                        break
                case "5":
                        print("Exiting program.")
                        switchh = False
                        break
                        
    