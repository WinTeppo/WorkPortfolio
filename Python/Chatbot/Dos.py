
import random

# STACK, SETS AND MAPS
usernames = set([])
userPassword = {}
temporaryData = set([])
login = []

greetingsInput = {'hi', 'hello', 'greeting', 'good day'}
greetingsOutput = ["Hi! If you need anything, just ask me.\n", "Hello! If you need something, you can always ask.\n",
                   "Greetings Human, welcome!\n", "Good day! How may I help you?\n"]

helpInput = {'help', 'you do', 'would you', 'need assistance'}
helpOutput = ["Certainly! What help do you need?\n",
              "I'll do my best to provide the information or guidance you are looking for.\n",
              "Sure! Please provide more details in order for me to help you or press HELP.\n",
              "Of course! I'd be happy to help you. What do you need assistance with?\n"]

questionInput = {'question', 'answer', 'information', 'privacy', 'ask'}
questionOutput = ["Please specify a particular question that you would like to ask. \n",
                  "Desired answers will be given to you upon asking your questions. \n",
                  "For more informations type HELP or ask further questions. \n",
                  "Yes! all user inputs are non-disclosed and is not shared externally. \n",
                  "B-link is a bot to assist you with all your inquiries, please ask anytime! \n"
                  "To ask questions you can type HELP for more choices. \n"]

farewellInput = {'goodbye', 'bye', 'see you', 'leave', 'thank you'}
farewellOutput = ["Goodbye, thank you for visiting BLink.Happy to serve you\n",
                  "Thank you for using BLink. See you for future concerns and questions\n",
                  "Thank you . And see you for your future transactions and inquiries.\n",
                  "Thank you, If you have no more questions and inquiries you may now log-out your account.\n",
                  "Welcome, Happy to serve you!\n"]

documents = {1: "barangay id", 2: "clearance", 3: "business", 4: "health certificate", 5: "solicitation letter",
             6: "cedula", 7: "indigency", 8: "scholarship", 9: "residency"}
questions1 = {1: "requirement", 2: "what", 3: "use", 4: "get", 5: "obtain",
              6: "renew", 7: "expire", 8: "expiration"}

primary = {1: "blink", 2: "you", 3: "request", 4: "suggest",
           5: "complaint", 6: "report", 7: "concern", 8: "problem", 9: "ordinance"}
official = {1: "barangay councilor", 2: "barangay captain",
            3: "barangay staff", 4: "sk councilor", 5: "sk chairperson"}
place = {1: "hall", 2: "post office", 3: "court", 4: "center", 5: "clinic", 6: "justice"}
questions2 = {1: "contact", 2: "what", 3: "who", 4: "where", 5: "when", 6: "open"}
initial = ""

def introductions(initial):
    if login:
        print("Hi, " + login[0] + ". You can type [HELP] for more choices or you can ask a question: ")
    else:
        print("Hi guest, Would you like to [LOGIN], [REGISTER], or ask a question: ")

    while True:
        initial = input(">> ")
        # LOGIN
        if initial.upper() == "LOGIN":
            while not login:
                if len(usernames) == 0:
                    print("There is no account yet in the database. Please register first.\n")
                    break
                else:
                    enterUsername = input("Please enter your username: ")
                    temporaryData.add(enterUsername)
                    if temporaryData.issubset(usernames):
                        temporaryData.clear()
                        break
                    else:
                        print("Try again.")
            while True:
                enterPassword = input("Please enter your password: ")
                if enterPassword == userPassword[enterUsername]:
                    print("Congratulations. You are now entered as ", enterUsername, ".\n")
                    login.append(enterUsername)
                    break
                else:
                    print("Try again.")
            return introductions(initial)

        # REGISTRATION
        elif initial.upper() == "REGISTER":
            while not login:
                newUsername = input("Please enter your desired username: ")
                temporaryData.add(newUsername)
                if newUsername.isspace() or newUsername == "" or newUsername.isnumeric():
                    print("Try again.")
                elif temporaryData.issubset(usernames):
                    print("The username is already used. Please try another nickname.")
                else:
                    temporaryData.clear()
                    break
            while True:
                newPassword = input("Please enter your password: ")
                if newPassword.isspace() or newPassword == "":
                    print("Try again.")
                elif newPassword == "GO BACK":
                    break
                else:
                    confirmPassword = input("Input again your password to confirm: ")
                    if newPassword == confirmPassword:
                        print("You have been successfully registered! \n"
                              "Returning you from the home portal. \n")
                        usernames.add(newUsername)
                        userPassword[newUsername] = newPassword
                        break
                    else:
                        print("Try again.")
            return introductions(initial)

        # HELP
        elif initial.upper() == "HELP":
            if login:
                print("Press [LOG-OUT] to log you out of your session. \n"
                      "Press [TYPE1] to know what type of questions to ask for Barangay Documents \n"
                      "Press [TYPE2] to know what type of questions to ask for other Barangay related information \n"
                      "Press [DOCS] to see options to avail a barangay document or ID. \n"
                      "Press [BOX] to see options to put in the suggestion/complain box.\n"
                      "Press [RSVE] to see options to reserve a barangay facility.\n")
            else:
                print("To use this feature, login first.\n")

        # LOG-OUT
        elif initial.upper() == "LOG-OUT":
            if login:
                login.pop()
                print("You have been logged out.\n")
            else:
                print("You did not login yet. Login first before you log-out.\n")
            return introductions(initial)

        # HELP - Pre-Register Documents
        elif initial.upper() == "TYPE1":
            if login:
                print("Here are the type of questions you can ask for Barangay Documents: \n"
                      "requirements, what, use, get, obtain, renew, expire, expiration \n")

        elif initial.upper() == "TYPE2":
            if login:
                print("Here are the type of questions you can ask for other Barangay informations: \n"
                      "contact, what, who, where, when, open \n")

        elif initial.upper() == "DOCS":
            if login:
                print("To pre-register items from the barangay press the following numbers: \n")
                print("[1] Barangay ID, [2] Barangay Clearance, [3] Business Permit, \n"
                      "[4] Health Certificate, [5] Solicitation Letter, [6] Cedula, \n"
                      "[7] Certificate of Indigency, [8] Scholarship, [9] Certificate of Residency\n")
            else:
                print("To use this feature, login first.\n")

        elif initial.upper() == "BOX":
            if login:
                print("To put online all your talks to improve the barangay, you may press the following numbers: \n")
                print("[10] Request / Suggestions, \n"
                      "[11] Complaint / Report, \n"
                      "[12] Concern / Problem\n")
            else:
                print("To use this feature, login first.\n")

        elif initial.upper() == "RSVE":
            if login:
                print("To reserve a place inside the barangay, you may press the following numbers\n")
                print("[13] Covered Court, \n"
                      "[14] Multi-purpose Hall, \n"
                      "[15] Club House\n"
                      "[16] School Gymnasium\n")
            else:
                print("To use this feature, login first.\n")

    # PROCESS
        # BARANGAY ID
        elif initial == "1":
            if login:
                print("To avail a barangay ID, you may pre-register here. \n"
                      "Please fill up all information below accurately:\n")
                while True:
                    name = input("Full Name: ")
                    if name == "" or name.isspace() or name.isnumeric():
                        print("Try to put a valid name.")
                    else:
                        break
                while True:
                    address = input("Address: ")
                    if address == "" or address.isspace() or address.isnumeric():
                        print("Try to put a valid address.")
                    else:
                        break
                while True:
                    birthDate = input("Birth Date: ")
                    if birthDate == "" or birthDate.isspace() or birthDate.isnumeric():
                        print("Try to put a valid birth date.")
                    else:
                        break
                while True:
                    birthPlace = input("Birth Place: ")
                    if birthPlace == "" or birthPlace.isspace() or birthPlace.isnumeric():
                        print("Try to put a valid birthplace.")
                    else:
                        break
                print("Successfully Pre-registered! \n"
                      "Prepare a PHP 100.00 fee and the necessary documents to claim your Barangay ID starting tomorrow. \n"
                      "(Note: We only accept walk-ins since you cannot get a Barangay ID through any online means.)\n")
            else:
                print("To use this feature, login first.\n")
            return introductions(initial)

        # BARANGAY CLEARANCE
        elif initial == "2":
            if login:
                print("To avail your Barangay Clearance ,you may pre-register here. \n"
                      "Please fill up all information below accurately:\n")
                while True:
                    name = input("Full Name: ")
                    if name == "" or name.isspace() or name.isnumeric():
                        print("Try to put a valid name.")
                    else:
                        break
                while True:
                    address = input("Address: ")
                    if address == "" or address.isspace() or address.isnumeric():
                        print("Try to put a valid address")
                    else:
                        break
                print("Successfully Pre-registered! \n"
                      "Kindly prepare a valid ID and a 1x1 picture when you are about to claim the said document. \n")
            else:
                print("To use this feature, login first. \n")
            return introductions(initial)

        # BUSINESS PERMIT
        elif initial == "3":
            if login:
                print("To avail a Business Permit, you may pre-register here. \n"
                      "Please fill up all information below accurately:\n")
                while True:
                    name = input("Business Name: ")
                    if name == "" or name.isspace() or name.isnumeric():
                        print("Try to put a valid name.")
                    else:
                        break
                while True:
                    address = input("Business Address: ")
                    if address == "" or address.isspace() or address.isnumeric():
                        print("Try to put a valid business address.")
                    else:
                        break
                while True:
                    contactNumber = input("Contact Number: ")
                    if contactNumber == "" or contactNumber.isspace():
                        print("Try to pt a valid contact number.")
                    else:
                        break
                while True:
                    nature = input("Nature of the Business: ")
                    if nature == "" or nature.isspace() or nature.isnumeric():
                        print("Try to put a valid nature business.")
                    else:
                        break
                while True:
                    numEmploy = input("Number of Employees: ")
                    if numEmploy == "" or numEmploy.isspace():
                        print("Try to put a valid Number of employees.")
                    else:
                        break
                while True:
                    hours = input("Business Operating Hours:")
                    if hours == "" or hours.isspace() or hours.isnumeric():
                        print("Try to put a valid Business Operating Hours")
                    else:
                        break
                print("Successfully Pre-registered! \n"
                      "Prepare a PHP 200.00 fee and the necessary documents \n"
                      "to claim your Business Permit starting tomorrow. \n")
            else:
                print("To use this feature, login first.")
            return introductions(initial)

        # BARANGAY HEALTH CERTIFICATE
        elif initial == "4":
            if login:
                print("To avail of a Barangay Health Certificate, \n"
                      "you may pre-register here. Please fill up all information below accurately:\n")
                while True:
                    name = input("Full Name: ")
                    if name == "" or name.isspace() or name.isnumeric():
                        print("Try to put a valid name")
                    else:
                        break
                while True:
                    address = input("Address: ")
                    if address == "" or address.isspace() or address.isnumeric():
                        print("Try to put a valid address")
                    else:
                        break
                while True:
                    birthdate = input("Date of Birth: ")
                    if birthdate == "" or birthdate.isspace() or birthdate.isnumeric():
                        print("Try to put valid birthdate.")
                    else:
                        break
                while True:
                    contactNumber = input("Contact Number: ")
                    if contactNumber == "" or contactNumber.isspace():
                        print("Try to put valid contact Number.")
                    else:
                        break
                while True:
                    medical = input("Medical History: ")
                    if medical == "" or medical.isspace() or medical.isnumeric():
                        print("Try to put valid medical history")
                    else:
                        break
                print("Successfully Pre-registered! \n"
                      "You can contact your barangay health center to inquire \n"
                      "about the information needed for a barangay health Certificate. \n")
            else:
                print("To use this feature, login first.")
            return introductions(initial)

        # SOLICITATION LETTER
        elif initial == "5":
            if login:
                print("To present a Solicitation Letter, you may pre-register here. \n"
                      "Please indicate the important details in your letter: \n")
                while True:
                    name = input("Full Name of Requester: ")
                    if name == "" or name.isspace() or name.isnumeric():
                        print("try to put a valid name.")
                    else:
                        break
                while True:
                    addressee = input("To whom it may concern: ")
                    if addressee == "" or addressee.isspace() or addressee.isnumeric():
                        print("Try to put a valid address.")
                    else:
                        break
                while True:
                    events = input("Event: ")
                    if events == "" or events.isspace() or events.isnumeric():
                        print("Try to put a valid event.")
                    else:
                        break
                while True:
                    funds = input("How much money would you like to solicit? PHP")
                    if funds == "" or funds.isspace():
                        print("Try to put a valid number.")
                    else:
                        break
                print("Successfully Pre-Registered! \n"
                      "Kindly go to the barangay hall for your solication letter approval! \n")
            else:
                print("To use this feature, login first.\n")
            return introductions(initial)

        # CEDULA
        elif initial == "6":
            if login:
                print("To avail your Cedula, you may pre-register here. "
                      "\nPlease indicate the important details in your letter:\n")
                while True:
                    name = input("Full Name: ")
                    if name == "" or name.isspace() or name.isnumeric():
                        print("Try to put a valid name.")
                    else:
                        break
                while True:
                    address = input("Address: ")
                    if address == "" or address.isspace() or address.isnumeric():
                        print("Try to put a valid Address.")
                    else:
                        break
                while True:
                    birthDate = input("Birth Date: ")
                    if birthDate == "" or birthDate.isspace() or birthDate.isnumeric():
                        print("Try to put a valid birthdate.")
                    else:
                        break
                while True:
                    occupation = input("Occupation: ")
                    if occupation == "" or occupation.isspace() or occupation.isnumeric():
                        print("Try to put a valid occupation")
                    else:
                        break
                while True:
                    income = input("Income: PHP")
                    if income == "" or income.isspace():
                        print("Try to put a valid income.")
                    else:
                        break
                    print("Successfully Pre-Registered! Pls bring your valid id, proof of income and work permit.\n "
                          "And kindly go to the barangay hall for your cedula!\n")
            else:
                print("To use this feature, login first.\n")
            return introductions(initial)

        # CERTIFICATE OF INDIGENCY
        elif initial == "7":
            if login:
                print("To avail your Certificate of Indigency, you may pre-register here. \n"
                      "Please fill up all information below accurately:\n")
                while True:
                    name = input("Full Name: ")
                    if name == "" or name.isspace() or name.isnumeric():
                        print("Try to put a valid name.")
                    else:
                        break
                while True:
                    address = input("Address: ")
                    if address == "" or address.isspace() or address.isnumeric():
                        print("Try to put a valid address.")
                    else:
                        break
                while True:
                    birthDate = input("Birth Date: ")
                    if birthDate == "" or birthDate.isspace() or birthDate.isnumeric():
                        print("Try to put a valid birth date.")
                    else:
                        break
                while True:
                    birthPlace = input("Birth Place: ")
                    if birthPlace == "" or birthPlace.isspace() or birthPlace.isnumeric():
                        print("Try to put a valid birthplace.")
                    else:
                        break
                while True:
                    profession = input("Occupation: ")
                    if profession == "" or profession.isspace() or profession.isnumeric():
                        print("Try to put a valid occupation.")
                    else:
                        break
                while True:
                    taxableAmount = input("Taxable Amount: PHP ")
                    if taxableAmount == "" or taxableAmount.isspace():
                        print("Try to put a valid taxable amount.")
                    else:
                        break
                while True:
                    communityTaxDue = input("Community Tax Due: PHP ")
                    if communityTaxDue == "" or communityTaxDue.isspace():
                        print("Try to put a valid community tax due.")
                    else:
                        break
                while True:
                    total = input("Total: PHP ")
                    if total == "" or total.isspace():
                        print("Try to put a valid community total.")
                    else:
                        break
                while True:
                    interest = input("Interest: PHP ")
                    if interest == "" or interest.isspace():
                        print("Try to put a valid community total.")
                    else:
                        break
                print("Successfully Pre-registered! \n"
                      "Prepare the necessary documents to claim your Certificate of Indigency starting tomorrow. \n")
            else:
                print("To use this feature, login first.\n")
            return introductions(initial)

        # BARANGAY SCHOLARSHIP
        elif initial == "8":
            if login:
                print("To avail Scholarship from the barangay, you may pre-register here. \n"
                      "Please fill up all information below accurately:\n")
                while True:
                    name = input("Full Name: ")
                    if name == "" or name.isspace() or name.isnumeric():
                        print("Try to put a valid name.")
                    else:
                        break
                while True:
                    address = input("Address: ")
                    if address == "" or address.isspace() or address.isnumeric():
                        print("Try to put a valid address.")
                    else:
                        break
                while True:
                    birthDate = input("Birth Date: ")
                    if birthDate == "" or birthDate.isspace() or birthDate.isnumeric():
                        print("Try to put a valid Birthdate.")
                    else:
                        break
                while True:
                    birthPlace = input("Birth Place: ")
                    if birthPlace == "" or birthPlace.isspace() or birthPlace.isnumeric():
                        print("Try to put a valid Birthplace.")
                    else:
                        break
                while True:
                    schoolName = input("Name of School: ")
                    if schoolName == "" or schoolName.isspace() or schoolName.isnumeric():
                        print("Try to put a valid School Name.")
                    else:
                        break
                while True:
                    schoolType = input("Type of School (Public/Private): ")
                    if schoolType == "" or schoolType.isspace() or schoolType.isnumeric():
                        print("Try to input a valid school Type.")
                    else:
                        break
                while True:
                    level = input("Grade Level: ")
                    if level == "" or level.isspace() or level.isnumeric():
                        print("Try to put a valid information.")
                    else:
                        break
                while True:
                    course = input("Course: ")
                    if course == "" or course.isspace() or course.isnumeric():
                        print("Try to put a valid course.")
                    else:
                        break
                while True:
                    registeredVoter = input("Are you a registered voter: ")
                    if registeredVoter == "" or registeredVoter.isspace() or registeredVoter.isnumeric():
                        print("Try to put a valid input.")
                    else:
                        break
                print("Successfully Pre-registered! \n"
                      "Prepare the necessary documents to be a scholar starting tomorrow. \n")
            else:
                print("To use this feature, login first.\n")
            return introductions(initial)

        # CERTIFICATE OF RESIDENCY
        elif initial == "9":
            if login:
                print("To avail a Certificate of Residency, you may pre-register here. \n"
                      "Please fill up all information below accurately:\n")
                while True:
                    name = input("Full Name: ")
                    if name == "" or name.isspace() or name.isnumeric():
                        print("Try to put a valid name.")
                    else:
                        break
                while True:
                    address = input("Address: ")
                    if address == "" or address.isspace() or address.isnumeric():
                        print("Try to put a valid address.")
                    else:
                        break
                while True:
                    birthDate = input("Birth Date: ")
                    if birthDate == "" or birthDate.isspace() or birthDate.isnumeric():
                        print("Try to put a valid Birth Date.")
                    else:
                        break
                print("Successfully Pre-registered! \n"
                      "Prepare a PHP 100.00 fee and bring Valid ID such as Passport ID or Driver’s License \n"
                      "and Proof of Residence such as electricity or water bills as a requirement in your submission \n"
                      "for your Certificate of Residency starting tomorrow. \n")
            else:
                print("To use this feature, login first.\n")
            return introductions(initial)

    # CITIZEN NEEDS
        # REQUEST / SUGGESTION
        elif initial == "10":
            if login:
                print("You are asking to fill up a request or suggestion to Barangay Dos.\n"
                      "Please fill up all information below accurately:\n")
                while True:
                    name = input("Full Name: ")
                    if name == "" or name.isspace() or name.isnumeric():
                        print("Input a valid name.")
                    else:
                        break
                while True:
                    address = input("Address: ")
                    if address == "" or address.isspace() or address.isnumeric():
                        print("Input a valid address.")
                    else:
                        break
                while True:
                    birthDate = input("Birth Date: ")
                    if birthDate == "" or birthDate.isspace() or birthDate.isnumeric():
                        print("Input a valid birth date.")
                    else:
                        break
                print("Successfully Sent! \n"
                      "Thank you for your request and suggestion to improve our barangay! \n"
                      "Your feedback is highly appreciated. \n")
            else:
                print("To use this feature, login first.\n")
            return introductions(initial)

        # COMPLAINT / REPORT
        elif initial == "11":
            if login:
                print("You are asking to fill up a file regarding your complaint/report to Barangay Dos. \n"
                      "Kindly provide the needed information below. : \n")
                while True:
                    complaintName = input("Full Name of Complainant: ")
                    if complaintName == "" or complaintName.isspace() or complaintName.isnumeric():
                        print("Input a valid name.")
                    else:
                        break
                while True:
                    address = input("Address: ")
                    if address == "" or address.isspace():
                        print("Input a valid address.")
                    else:
                        break
                while True:
                    respondentName = input("Full Name of Respondent: ")
                    if respondentName == "" or respondentName.isspace() or respondentName.isnumeric():
                        print("Input a valid Respondent Name")
                    else:
                        break
                while True:
                    complaintReport = input("State your complaint/report.: ")
                    if complaintReport == "" or complaintReport.isspace() or complaintReport.isnumeric():
                        print("Input a valid Complaint report")
                    else:
                        break
                print("Successfully Sent! \n"
                      "Your report has been addressed. kindly wait patiently for the response.\n")
            else:
                print("To use this feature, login first.\n")
            return introductions(initial)

        # CONCERN / PROBLEM
        elif initial == "12":
            if login:
                print("You are asking to file a concern /problem to Barangay Dos\n"
                      "Kindly fill up the needed information below accurately:\n")
                while True:
                    name = input("Full Name of Complainant: ")
                    if name == "" or name.isspace() or name.isnumeric():
                        print("Input a valid name.")
                    else:
                        break
                while True:
                    address = input("Address ")
                    if address == "" or address.isspace() or address.isnumeric():
                        print("Input a valid address.")
                    else:
                        break
                while True:
                    informantAddress = input("Please address your concerns here ")
                    if informantAddress == "" or informantAddress.isspace() or informantAddress.isnumeric():
                        print("Input your concerns and complaints.")
                    else:
                        break
                while True:
                    locationProblem = input("Kindly specify the location of the problem you are stating ")
                    if locationProblem == "" or locationProblem.isspace() or locationProblem.isnumeric():
                        print("Input a valid  location")
                    else:
                        break
                print("Successfully Send!.\n"
                      "Your concerns are being addressed,kindly wait for our staff to process your request.\n")
            else:
                print("To use this feature, login first.\n")
            return introductions(initial)

        # COVERED COURT
        elif initial == "13":
            if login:
                print("You are asking to reserve a place in Barangay Dos for a Covered Court.\n"
                      "Please fill up all information below accurately:\n")
                while True:
                    name = input("Full Name of Renter: ")
                    if name == "" or name.isspace() or name.isnumeric():
                        print("Input a valid name.")
                    else:
                        break
                while True:
                    address = input("Address ")
                    if name == "" or address.isspace() or address.isnumeric():
                        print("Input a valid address.")
                    else:
                        break
                while True:
                    date = input("Date: ")
                    if date == "" or date.isspace() or date.isnumeric():
                        print("Input a valid date.")
                    else:
                        break
                while True:
                    timeIn = input("Time In: ")
                    if timeIn == "" or timeIn.isspace() or timeIn.isnumeric():
                        print("Input a valid  timeIn.")
                    else:
                        break
                while True:
                    timeOut = input("Time Out: ")
                    if timeOut == "" or timeOut.isspace() or timeOut.isnumeric():
                        print("Input a valid  time out.")
                    else:
                        break
                while True:
                    peopleQuantity = input("Number of People: ")
                    if peopleQuantity == "" or peopleQuantity.isspace():
                        print("Input a valid peopleQuantity.")
                    else:
                        break
                print("Your request has been sent!.\n"
                      "Kindly wait fo further response regarding your request.\n")
            else:
                print("To use this feature, login first.\n")
            return introductions(initial)

        # MULTI-PURPOSE HALL
        elif initial == "14":
            if login:
                print("You are asking to reserve a place in Barangay Dos for a Multi Purpose Hall.\n"
                      "Please fill up all information below accurately:\n")
                while True:
                    name = input("Full Name of Renter: ")
                    if name == "" or name.isspace() or name.isnumeric():
                        print("Input a valid name.")
                    else:
                        break
                while True:
                    address = input("Address ")
                    if name == "" or address.isspace() or address.isnumeric():
                        print("Input a valid address.")
                    else:
                        break
                while True:
                    date = input("Date: ")
                    if date == "" or date.isspace() or date.isnumeric():
                        print("Input a valid date.")
                    else:
                        break
                while True:
                    timeIn = input("Time In: ")
                    if timeIn == "" or timeIn.isspace() or timeIn.isnumeric():
                        print("Input a valid  timeIn.")
                    else:
                        break
                while True:
                    timeOut = input("Time Out: ")
                    if timeOut == "" or timeOut.isspace() or timeOut.isnumeric():
                        print("Input a valid  time out.")
                    else:
                        break
                while True:
                    peopleQuantity = input("Number of People: ")
                    if peopleQuantity == "" or peopleQuantity.isspace():
                        print("Input a valid number.")
                    else:
                        break
                print("Your request has been sent!.\n"
                      "Kindly wait fo further response regarding your request.\n")
            else:
                print("To use this feature, login first.\n")
            return introductions(initial)

        # CLUB HOUSE
        elif initial == "15":
            if login:
                print("You are asking to reserve a place in Barangay Dos for a Club House.\n"
                      "Please fill up all information below accurately:\n")
                while True:
                    name = input("Full Name of Renter: ")
                    if name == "" or name.isspace() or name.isnumeric():
                        print("Input a valid name.")
                    else:
                        break
                while True:
                    address = input("Address ")
                    if name == "" or address.isspace() or address.isnumeric():
                        print("Input a valid address.")
                    else:
                        break
                while True:
                    date = input("Date: ")
                    if date == "" or date.isspace() or date.isnumeric():
                        print("Input a valid date.")
                    else:
                        break
                while True:
                    timeIn = input("Time In: ")
                    if timeIn == "" or timeIn.isspace() or timeIn.isnumeric():
                        print("Input a valid  timeIn.")
                    else:
                        break
                while True:
                    timeOut = input("Time Out: ")
                    if timeOut == "" or timeOut.isspace() or timeOut.isnumeric():
                        print("Input a valid  time out.")
                    else:
                        break
                while True:
                    peopleQuantity = input("Number of People: ")
                    if peopleQuantity == "" or peopleQuantity.isspace():
                        print("Input a valid peopleQuantity.")
                    else:
                        break
                print("Your request has been sent!.\n"
                      "Kindly wait fo further response regarding your request.\n")
            else:
                print("To use this feature, login first.\n")
            return introductions(initial)

        # SCHOOL GYMNASIUM
        elif initial == "16":
            if login:
                print("You are asking to reserve a place in Barangay Dos for a School Gymnasium.\n"
                      "Please fill up all information below accurately:\n")
                while True:
                    name = input("Full Name of Renter: ")
                    if name == "" or name.isspace() or name.isnumeric():
                        print("Input a valid name.")
                    else:
                        break
                while True:
                    address = input("Address ")
                    if address == "" or address.isspace() or address.isnumeric():
                        print("Input a valid address.")
                    else:
                        break
                while True:
                    date = input("Date: ")
                    if date == "" or date.isspace() or date.isnumeric():
                        print("Input a valid date.")
                    else:
                        break
                while True:
                    timeIn = input("Time In: ")
                    if timeIn == "" or timeIn.isspace() or timeIn.isnumeric():
                        print("Input a valid  timeIn.")
                    else:
                        break
                while True:
                    timeOut = input("Time Out: ")
                    if timeOut == "" or timeOut.isspace() or timeOut.isnumeric():
                        print("Input a valid  time out.")
                    else:
                        break
                while True:
                    peopleQuantity = input("Number of People: ")
                    if peopleQuantity == "" or peopleQuantity.isspace():
                        print("Input a valid peopleQuantity.")
                    else:
                        break
                print("Your request has been sent!.\n"
                      "Kindly wait fo further response regarding your request.\n")
            else:
                print("To use this feature, login first.\n")
            return introductions(initial)


    # CHAT WITH THE BOT
        # GREETINGS
        elif initial in greetingsInput:
            print(random.choice(greetingsOutput))

        # HELP
        elif initial in helpInput:
            print(random.choice(helpOutput))

        # QUESTION
        elif initial in questionInput:
            print(random.choice(questionOutput))

        # FAREWELL
        elif initial in farewellInput:
            print(random.choice(farewellOutput))

    # QUESTIONS
        # BARANGAY ID
        elif initial.__contains__(documents[1]):
            if initial.__contains__(questions1[1]):
                print("The requirements of getting a barangay ID are the following:\n"
                      "* 2x2 Picture\n"
                      "* Photocopy of Birth Certificate or Other ID's\n")
            elif initial.__contains__(questions1[2]):
                print("A Barangay ID, also known as a Barangay Identification Card, \n"
                      "is an identification document issued to residents of the barangay in the Philippines. \n"
                      "The Barangay ID serves as proof of residency and is typically issued by the barangay office \n"
                      "to individuals who reside or work within the barangay. \n")
            elif initial.__contains__(questions1[3]):
                print("The Barangay ID is used as a form of identification inside the barangay. \n"
                      "But it may not be universally accepted as a valid identification, \n"
                      "since it is considered as a secondary ID\n")
            elif initial.__contains__(questions1[4]) or initial.__contains__(questions1[5]):
                print("You can get your ID by visiting our barangay hall or by contacting our barangay officials.\n"
                      "You can also pre-order barangay ID by logging in and pressing [1] in the main message below.\n")
            elif initial.__contains__(questions1[6]):
                print("To renew your barangay ID, kindly visit the barangay hall and inquire about the renewal process. \n"
                      "You will need to submit updated documents and fill out a form.\n")
            elif initial.__contains__(questions1[7]) or initial.__contains__(questions1[8]):
                print("Our barangay ID expires within 2 years. But you can renew it after the expiration ends.\n")
            else:
                print("We do not get what you said. But we understood that you want to know about *Barangay ID*, \n"
                      "to get the *Barangay ID* please press [1].\n")

        # BARANGAY CLEARANCE
        elif initial.__contains__(documents[2]):
            if initial.__contains__(questions1[1]):
                print("The requirements of getting a barangay clearance are the following:\n"
                      "* Valid ID (Latest)\n"
                      "* Completed Application Form\n"
                      "* Certificate of residency\n  ")
            elif initial.__contains__(questions1[2]):
                print("A barangay clearance is a document issued by the barangay \n"
                      "that certifies an individual's residency and good standing within the community.\n")
            elif initial.__contains__(questions1[3]):
                print("It is often required for various purposes, \n"
                      "such as employment, business permits, or other legal transactions.\n")
            elif initial.__contains__(questions1[4]) or initial.__contains__(questions1[5]):
                print("You must visit your Barangay Captain and speak to the officer if the captain is not there.\n"
                      "Fill out the Application Form.\nPay the Barangay Clearance Fee.\n"
                      "Get the Barangay Clearance and sign the logbook.\n"
                      "You can also pre-register to get a barangay clearance by logging in \n"
                      "and pressing [2] in the main message below.\n")
            elif initial.__contains__(questions1[6]):
                print("Get a renewal application form for a barangay clearance at your barangay hall.\n"
                      "Submit the requirements for assessment.\n"
                      "Pay the processing fee and keep the receipts.\n"
                      "Return to your barangay hall on the specified date by your LGU to get your barangay clearance.\n")
            elif initial.__contains__(questions1[7]) or initial.__contains__(questions1[8]):
                print("The barangay clearance is valid for six months from the date of issuance.\n")
            else:
                print("We do not get what you said. But we understood that you want to know about *Barangay Clearance*, \n"
                      "to get the *Barangay Clearance* please login and press [2].\n")

        # BUSINESS PERMIT
        elif initial.__contains__(documents[3]):
            if initial.__contains__(questions1[1]):
                print("The requirements for applying for a business permits are the following:\n"
                      "* DTI Registration Certificate\n"
                      "* Barangay Clearance\n"
                      "* Community Tax Certificate\n"
                      "* Lease contract or Tax Declaration\n"
                      "* Building Permit\n* Fire Safety and Inspection Permit\n"
                      "* Sanitary Permit\n"
                      "* Security Permit\n"
                      "* DENR clearance\n"
                      "* Police Clearance\n"
                      "* Electrical inspection permit\n"
                      "* Zoning Permit\n")
            elif initial.__contains__(questions1[2]):
                print("A business permit is a legal document that serves as a proof of compliance \n"
                      "within the barangay regulating structural appearances and safety.  \n")
            elif initial.__contains__(questions1[3]):
                print("The use of business permit serves as a proof that your business follows the laws and ordinances. \n")
            elif initial.__contains__(questions1[4]) or initial.__contains__(questions1[5]):
                print("To Obtain Business Permit, first you need to prepare your business documents, \n"
                      "second is to go to the nearest barangay hall to process your documents, \n"
                      "and lastly, pay your business clearance fee that ranges from PHP 500-1000. \n"
                      "If you have already completed all the requirements \n"
                      "you can now login and pre-register by pressing [3]. \n")
            elif initial.__contains__(questions1[6]):
                print("To renew your Business Permit, you need to prepare the following document:\n"
                      "* Old Business Permit\n"
                      "* Latest Cedula\n"
                      "* Valid DTI permit.\n"
                      "Afterwards, apply for a renewal of your business permit at the barangay hall \n"
                      "and pay for the processing fee.\n")
            elif initial.__contains__(questions1[7]) or initial.__contains__(questions1[8]):
                print("The Permit is valid within the year of issuance or until a new mayor's permit is needed.\n")
            else:
                print("We do not get what you said. But we understood that you want to know about *Business Permit*, \n"
                      "to get the *Business Permit* please login and press [3].\n")

        # BARANGAY HEALTH CERTIFICATE
        elif initial.__contains__(documents[4]):
            if initial.__contains__(questions1[1]):
                print("The requirements of a health certificates are:\n"
                      "* birth certificate\n"
                      "* certificate of residency\n"
                      "* vaccination card\n"
                      "* medical laboratory result \n"
                      "* PHP 500\n  ")
            elif initial.__contains__(questions1[2]):
                print("A barangay health certificate is a document that certifies \n"
                      "that you have undergone a health check-up at the barangay health center \n"
                      "and that you do not have any signs or symptoms of any communicable diseases.\n")
            elif initial.__contains__(questions1[3]):
                print("The use of health certificate is a document that attests to a person’s  state of well-being \n"
                      "either physically, mentally, spiritually, and emotionally.\n")
            elif initial.__contains__(questions1[4]) or initial. __contains__(questions1[5]):
                print("You can get your barangay health certificate \n"
                      "by visiting our barangay health center or by contacting our barangay doctor. \n"
                      "You can also pre-register to get a barangay health certificate \n"
                      "by logging in and pressing [4] in the main message below.\n")
            elif initial.__contains__(questions1[7]) or initial.__contains__(questions1[8]):
                print("The barangay clearance is valid for six months from the date of issuance.\n")
            else:
                print("We do not get what you said. \n"
                      "But we understood that you want to know about *Barangay Health Certificate*, \n"
                      "to get the *Barangay Health Certificate* please login and press [4].")

        # SOLICITATION LETTER
        elif initial.__contains__(documents[5]):
            if initial.__contains__(questions1[1]):
                print("The requirements of getting a Solicitation Letter are the following:\n"
                      "* Name of Solicitor/s \n"
                      "* Proof of Residency \n"
                      "* Purpose of Solicitation")
            elif initial.__contains__(questions1[2]):
                print("A solicitation letter is a formal written request or appeal \n"
                      "for support, assistance, or donations from individuals, organizations, or businesses. \n")
            elif initial.__contains__(questions1[3]):
                print("Solicitation letters are commonly used by non-profit organizations, \n"
                      "charities, schools, sports teams, and other organizations \n"
                      "that rely on outside support to fund their activities. \n")
            elif initial.__contains__(questions1[4]) or initial.__contains__(questions1[5]):
                print("You can get your solicitation letter by visiting our barangay hall \n"
                      "or by contacting our barangay officials. \n"
                      "You can also pre-register to get a cedula by logging in \n"
                      "and pressing [5] in the main message below.\n\n")
            elif initial.__contains__(questions1[6]):
                print("You can renew your Solicitation Letter as soon your Solicitation Letter expires\n")
            elif initial.__contains__(questions1[7]) or initial.__contains__(questions1[8]):
                print("The expiration of  a Solicitation Letter will depend on the date on the event. \n"
                      "Typically it will last by 1-2 months.\n")
            else:
                print("We do not get what you said. But we understood that you want to know about *Solicitation Letter*, \n"
                      "to get the *Solicitation Letter* please login and press [5].\n")

        # CEDULA
        elif initial.__contains__(documents[6]):
            if initial.__contains__(questions1[1]):
                print("The requirements  for Cedula is \n"
                      "* Any Valid Identification \n"
                      "* Proof of Income \n"
                      "* Work Permit\n")
            elif initial.__contains__(questions1[2]):
                print("A Cedula or Community Tax Certificate is issued to a person \n"
                      "or corporation upon payment of the Community tax.\n")
            elif initial.__contains__(questions1[3]):
                print("The Cedula is used for requirements on Job Company, \n"
                      "applying for a passport, or applying for Business Permit\n")
            elif initial.__contains__(questions1[4]) or initial.__contains__(questions1[5]):
                print("You can get your cedula by visiting our barangay hall or by contacting our barangay officials. \n"
                      "You can also pre-register to get a cedula by logging in \n"
                      "and pressing [6] in the main message below.\n")
            elif initial.__contains__(questions1[6]):
                print("You can renew your Cedula as soon your Cedula expires")
            elif initial.__contains__(questions1[7]) or initial.__contains__(questions1[8]):
                print("The expiration of  a Cedula is one year from the date of issuance.\n")
            else:
                print("We do not get what you said. But we understood that you want to know about *Cedula*, \n"
                      "to schedule for obtaining a *Cedula* please login and press [6].\n")

        # CERTIFICATE OF INDIGENCY
        elif initial.__contains__(documents[7]):
            if initial.__contains__(questions1[1]):
                print("The requirements for a Certificate of Indigency include: \n"
                      "* Proof of income,\n"
                      "* Valid IDs\n")
            elif initial.__contains__(questions1[2]):
                print("A Certificate of Indigency is a document certifying an individual's financial hardship \n"
                      "and inability to afford certain expenses or fees, \n"
                      "typically issued by a government agency, social welfare department, or court.\n")
            elif initial.__contains__(questions1[3]):
                print("It is used to provide individuals with financial hardship access \n"
                      "to benefits, services, or exemptions from fees that they cannot afford.\n")
            elif initial.__contains__(questions1[4]) or initial.__contains__(questions1[5]):
                print("To get a barangay certificate, you can go to barangay hall and tell the barangay staff \n"
                      "that you want to get a clearance or certificate of residency. \n"
                      "You can also pre-register to get a Certificate of indigency by logging in \n"
                      "and pressing [7] in the main message below.\n")
            elif initial.__contains__(questions1[6]):
                print("To renew your certificate, you may need to provide updated documents \n"
                      "and undergo another assessment to determine your eligibility. \n"
                      "You may also need to update your certificate if there are changes \n"
                      "to your financial situation or personal information.\n")
            elif initial.__contains__(questions1[7]) or initial.__contains__(questions1[8]):
                print("A certificate of indigency is usually valid for a year and needs to be renewed annually. \n")
            else:
                print("We do not get what you said. \n"
                      "But we understood that you want to know about *Certificate of indigency*, \n"
                      "to schedule for obtaining a *Certificate of indigency* please login and press [7].\n")

        # BARANGAY SCHOLARSHIP
        elif initial.__contains__(documents[8]):
            if initial.__contains__(questions1[1]):
                print("The requirements of getting a Barangay Scholarship are the following:\n"
                      "* Certificate of Grades / Report Card\n"
                      "* Certificate of Residency\n"
                      "* Certificate of Enrollment\n"
                      "* Letter of Intent addressed to the Barangay Captain.\n")
            elif initial.__contains__(questions1[2]):
                print("Barangay Scholarship is a type of scholarship \n"
                      "where the barangay will fund you and your tuition and other fees.\n")
            elif initial.__contains__(questions1[3]):
                print("The use of the Scholarship is for the student to lift their burden financially \n"
                      "to the educational institutions they are studying \n"
                      "provided that the recipient is within the barangay.\n")
            elif initial.__contains__(questions1[4]) or initial.__contains__(questions1[5]):
                print("You can get a barangay scholarship by visiting our barangay hall \n"
                      "or by contacting our barangay officials. \n"
                      "You can also pre-register to get a barangay scholarship by logging in \n"
                      "and pressing [8] in the main message below.\n")
            elif initial.__contains__(questions1[7]) or initial.__contains__(questions1[8]):
                print("The scholarship expires after the end of the academic year \n"
                      "or when the student failed to meet the range on his/her General Weighted Average \n"
                      "that is necessary to maintain the scholarship.\n")
            else:
                print("We do not get what you said. \n"
                      "But we understood that you want to know about *Barangay Scholarship*, \n"
                      "to schedule for obtaining a *Barangay Scholarship* please login and press [8].\n")

        # CERTIFICATE OF RESIDENCY
        elif initial.__contains__(documents[9]):
            if initial.__contains__(questions1[1]):
                print("The requirements for a Certificate of Residency typically include: \n"
                      "* Two forms of Identification: Passport/Driver's License\n"
                      "* Proof of address in the form of a utility bill \n")
            elif initial.__contains__(questions1[2]):
                print("The Certificate of Residency is a document certifying your stay in a barangay.\n")
            elif initial.__contains__(questions1[3]):
                print("It is used when Employers, educational institutions, and other organizations \n"
                      "frequently require a barangay certificate of residency to confirm your residency in the barangay. \n"
                      "This document certifies that you are a good resident \n"
                      "in the barangay and have a good moral character.\n")
            elif initial.__contains__(questions1[4]) or initial.__contains__(questions1[5]):
                print("You can get your Certificate of Residency by visiting our barangay hall \n"
                      "or by contacting our barangay officials. \n"
                      "Bring all the requirements, submit it and pay the fees needed. \n"
                      "You can also pre-register to get a Certificate of Residency by logging in \n"
                      "and pressing [9] in the main message below.\n")
            elif initial.__contains__(questions1[7]) or initial.__contains__(questions1[8]):
                print("The Certificate of Residency has no expiration date. \n"
                      "However, requesting companies always prefer and require it newly issued. \n"
                      "They require a certificate that was issued within the last six months.\n")
            else:
                print("We do not get what you said. \n"
                      "But we understood that you want to know about Certificate of Residency, \n"
                      "to schedule for obtaining a Certificate of Residency please login and press [9].\n")

        # APPLICATION FOR BARANGAY CLERK
        elif initial.__contains__("clerk"):
            if initial.__contains__(questions1[1]):
                print("The requirements for applying as a barangay clerk are the following:\n"
                      "* Resume\n"
                      "* Primary ID and Barangay ID\n"
                      "* Consent Form\n")
            elif initial.__contains__(questions1[2]):
                print("Barangay Clerk is the one who manages the official transaction inside the barangay.\n")
            elif initial.__contains__("apply"):
                print("To apply as a barangay clerk simply send the requirements \n"
                      "to the barangay hall and register there.n")
            else:
                print("We do not get what you said. \n"
                      "But we understood that you want to know about *Applying as a Barangay Clerk*, \n"
                      "to know more about *Barangay Clerk*. please say *what is a barangay clerk*.\n")

        # PRIMARY BOT
        elif initial.__contains__(primary[1]) or initial.__contains__(primary[2]):
            if initial.__contains__(questions2[1]):
                print("As a chatbot, I do not have a contact details. But I can entertain you always\n"
                      "just ask me here in the chat.\n")
            elif initial.__contains__(questions2[2]) or initial.__contains__(questions2[3]):
                print("BLINK is the official chatbot of Barangay Dos. \n"
                      "Always ready to serve people in Dos.\n")
            elif initial.__contains__(questions2[4]):
                print("You can use the bot anywhere as long as you have proper internet connection.\n")
            elif initial.__contains__(questions2[5]) or initial.__contains__(questions2[6]):
                print("I am always available to chat with you everyday, anytime, anywhere \n"
                      "just make sure that you have proper internet connection to chat with me.\n")
            elif initial.__contains__("real") or initial.__contains__("fake"):
                print("I am not real. I am a virtual bot ready to assist you at anytime.\n")
            elif initial.__contains__("name") or initial.__contains__("call"):
                print("BLINK is the name of this bot. 'B' stands for Barangay and 'LINK' means it connects the Barangay\n"
                      "Citizens and Barangay officials to maintain unity and provide assistance in Barangay DOS.\n")
            elif initial.__contains__("purpose") or initial.__contains__("function"):
                print("The BLINK bot of Barangay Dos has several purposes such as; can answer frequently asked questions,\n"
                      "providing contact details of barangay officials, and offering guidance on various topics. \n"
                      "Next, it can also act as a platform for residents to request services or issues to the barangay. \n"
                      "In case of emergencies, it can provide immediate information, provide contact details for \n"
                      "emergency services, and guidance to residents, \n")
            elif initial.__contains__("language") or initial.__contains__("english"):
                print("Unfortunately, the only language that is supported by our chatbot is English language, \n"
                      "but we're working for future improvements regarding language support.\n")
            elif initial.__contains__("create") or initial.__contains__("built"):
                print("This chatbot was created to help our countrymen in a community to facilitate the response \n"
                      "to their questions, inquiries, concerns and suggestions. \n Accommodating too many people in "
                      "the Barangay who will come here at the same time will also be avoided.\n")
            else:
                print("We do not get what you said. But we understood that you want to know about *BLINK*, \n"
                      "to know more about this topic, please enter *what is blink*.\n")

        # REQUEST/SUGGESTION
        elif initial.__contains__(primary[3]) or initial.__contains__(primary[4]):
            if initial.__contains__(questions2[1]):
                print("For your request/suggestion on improving the barangay, \n"
                      " you may contact the barangay at 09123456789.\n")
            elif initial.__contains__(questions2[2]):
                print("A Barangay request/suggest is a form of communication \n"
                      "that is used to express a desire for action or offer guidance. \n")
            elif initial.__contains__(questions2[3]):
                print("For your request/suggestion, you can ask for assistance or can give it to Mr. Steve Haringtton. \n")
            elif initial.__contains__(questions2[4]):
                print("For your request, please look for Mr. Steve Harrington at the front desk of Barangay Hall.\n")
            elif initial.__contains__(questions2[5]) or initial.__contains__(questions2[6]):
                print("The Barangay Dos is always available for your request/suggestion 24/7. \n")
            else:
                print("We do not get what you said. But we understood that you want to know about *request/suggestion*, \n"
                      "to know more about this topic, please enter *what is request or what is suggestion*.\n")

        # COMPLAINT / REPORT
        elif initial.__contains__(primary[5]) or initial.__contains__(primary[6]):
            if initial.__contains__(questions2[1]):
                print("To address your complaints and report, you can call the barangay secretary at  +63 87937432 \n")
            elif initial.__contains__(questions2[2]):
                print(
                    "The barangay complaint/report is the process to address your concerns \n"
                    "and request by either visiting or contacting the barangay.\n")
            elif initial.__contains__(questions2[3]):
                print("The staff that will help you to address your complaint/report is the barangay secretary.\n"
                      "she will help you process your complaints and request. \n")
            elif initial.__contains__(questions2[4]):
                print(
                    "You can look for the barangay secretary at the 1st floor of the barangay hall \n"
                    "to address your complaint/request or you can contact us .\n")
            elif initial.__contains__(questions2[5]) or initial.__contains__(questions2[6]):
                print("The Barangay Dos is always available for your concerns and request 24/7,\n"
                      "just schedule your visit or call us at +63 87937432 whenever you have concerns.\n")
            else:
                print("We do not get what you said. But we understood that you want to know about *Complaints/Reports*\n"
                      " to know more about this topic, please enter *What is Complaints/Reports*\n")

        # CONCERN / PROBLEM
        elif initial.__contains__(primary[7]) or initial.__contains__(primary[8]):
            if initial.__contains__(questions2[1]):
                print("For your concerns or problems you may call +63 6584215896. \n")
            elif initial.__contains__(questions2[2]):
                print("Barangay concerns or problems refer to the issues \n"
                      "and challenges that affect a resident of Barangay Dos. \n")
            elif initial.__contains__(questions2[3]):
                print("For more question regarding concerns or problems find \n"
                      "our Barangay Tanod Sir Kurt Chebano located in Barangay Dos Hall. \n")
            elif initial.__contains__(questions2[4]):
                print("For concerns or problems, you can request concern/problem \n" 
                      "form and drop into our Barangay Dos Concern/Problem Box \n" 
                      "located in Barangay Dos near Alfamart Dos beside Angels Burger \n")
            elif initial.__contains__(questions2[5]) or initial.__contains__(questions2[6]):
                print("Our barangay hall is open for concerns/problems from Monday to Friday, \n"
                      "from 7:00 AM and will be closing at 10:00PM. \n")
            else:
                print("We do not get what you said. But we understood that you want to know about *Concern/Problem*, \n" 
                      "to know more about this topic, please enter *what is concern/problem*. \n")

        # ORDINANCE
        elif initial.__contains__(primary[9]):
            if initial.__contains__(questions2[2]):
                print("A barangay ordinance is a law or regulation enacted by the Barangay Dos. \n")
            elif initial.__contains__("curfew"):
                print("Barangay Dos, Ordinance declares the period and time \n"
                      "from 9:00 PM to 4:00 AM. As curfew hours.\n")
            elif initial.__contains__("safety helmets"):
                print("Barangay Dos, declares the use of safety helmet that requires all persons \n"
                      "who use motorcycles, bicycles, skateboards, rollerblades, \n"
                      "or similar forms of transportation or leisure equipment\n")
            elif initial.__contains__("smoking") or initial.__contains__("smoke"):
                print("Barangay Dos declares anti-smoking ,that prohibits or regulates smoking in public places, \n"
                      "public buildings, public vehicles, or other areas within the barangay. \n")
            elif initial.__contains__("drug"):
                print("Barangay Dos, that declares anti-drug, regulates the use, sale, distribution, possession, \n"
                      "cultivation, manufacture, or transport of illegal drugs or drug paraphernalia within the barangay\n")
            elif initial.__contains__("vandal"):
                print("Barangay Dos, declares anti-vandalism, prohibit \n"
                      "and penalize the acts of vandalism within the barangay.\n")
            else:
                print("We do not get what you said. But we understood that you want to know about *Ordinance*, \n"
                      "to know more about this topic, please enter *what is ordinance*. \n")

        # BARANGAY COUNCILOR
        elif initial.__contains__(official[1]):
            if initial.__contains__(questions2[1]):
                print("To reach out to the Barangay Councilor regarding your concern\n"
                      "simply contact them via phone +639351431669\n")
            elif initial.__contains__(questions2[2]):
                print("The Barangay Councilor are mandated to plan development projects\n"
                      "and implemented Government policies and activities in the community\n"
                      "create projects in its territory and to deliver basic services of the government to the people\n")
            elif initial.__contains__(questions2[3]):
                print("The Barangay Kagawad or Barangay Councilor of Barangay Dos , Bacoor, Cavite are as follows:\n"
                      "* Jennylle Fate Cebrian Adao\n"
                      "* Kenneth Kyle Tuñacao Apolinar\n"
                      "* Aldrin John M. Calata\n"
                      "* Princess Nicole Cunanan Dizon\n"
                      "* Mary Joy Arańo Landicho\n"
                      "* Abdullah Balines Tidoy\n"
                      "* Raeann Collene Vasallaje Tinamisan\n")
            elif initial.__contains__(questions2[4]):
                print("Barangay Councilor Office is located at the 2nd Flr. \n"
                      "of the Barangay Hall of Barangay Dos, Bacoor City, Cavite\n")
            elif initial.__contains__("term") or initial.__contains__("election"):
                print("The term of a Barangay Councilor in the Philippines lasts for three years.\n"
                      "They are elected by the residents of the barangay during the Barangay\n"
                      "and Sangguniang Kabataan (SK) elections, which are held every three years.\n")
            elif initial.__contains__("job") or initial.__contains__("role"):
                print("The job / role of a barangay councilor are\n"
                      "a. respond to their queries and investigate their concerns (casework)\n"
                      "b. communicate council decisions that affect the barangay.\n"
                      "c. know and work with representatives of local organisations, interest groups and businesses.\n"
                      "d. represent their views at council meetings.\n")
            else:
                print("We do not get what you said. But we understood that you want to know about *BLINK*, \n"
                      "to know more about this topic, please enter *what is blink*.\n")

        # BARANGAY CAPTAIN
        elif initial.__contains__(official[2]):
            if initial.__contains__(questions2[1]):
                print("To reach out to the Barangay Captain regarding your concern \n"
                      "simply contact via phone +63 935-143-1669 \n")
            elif initial.__contains__(questions2[2]):
                print("A Barangay Captain is an elected official who serves \n"
                      "as the highest-ranking local government executive in a barangay, \n*"
                      "responsible for governance, administration, service delivery, \n"
                      "and representing the residents' interests. \n")
            elif initial.__contains__(questions2[3]):
                print("The Barangay Captain is Capt. John Godwin Tejuco. \n")
            elif initial.__contains__(questions2[4]):
                print("Barangay Councilor Office is located at the 3rd Flr. \n"
                      "of the Barangay Hall of Barangay Dos, Bacoor City, Cavite. \n")
            elif initial.__contains__("term") or initial.__contains__("election"):
                print("The term of a Barangay Captain in the Philippines lasts for three years. \n"
                      "They are elected by the residents of the barangay during the Barangay \n"
                      "and Sangguniang Kabataan (SK) elections, which are held every three years. \n")
            elif initial.__contains__("job"):
                print("The Job of Barangay Captain is to lead and oversee the governance, \n"
                      "administration, and delivery of basic services within a barangay. \n"
                      "They work to maintain peace and order, implement local ordinances, \n"
                      "coordinate with government agencies, resolve disputes, and address the needs of the community.\n")
            else:
                print("We do not get what you said. But we understood that you want to know about *Barangay Captain*, \n"
                      "to know more about this topic, please enter *What is Barangay Captain*.  \n ")

        # BARANGAY STAFF
        elif initial.__contains__(official[3]):
            if initial.__contains__(questions2[1]):
                print("To reach out to the Barangay Staffs regarding your concern simply contact via hotline 8887-9965 \n")
            elif initial.__contains__(questions2[2]):
                print("The Barangay Staff is the Barangay tanod, also known as a barangay police officer; \n"
                      "is the lowest level of law enforcement officer in the Philippines.\n")
            elif initial.__contains__(questions2[3]):
                print("The Barangay Tanods are: \n"
                      "Mr. Lemuel Diosdado \n"
                      "Ms. Caty Reyes \n"
                      "Mr. Jose Malaya \n")
            elif initial.__contains__(questions2[4]):
                print("Barangay Staff Office is located at the 1st Flr. of the Barangay Hall \n"
                      "of Barangay Dos, Bacoor City, Cavite\n ")
            elif initial.__contains__("term") or initial.__contains__("election"):
                print("The term of appointment of Barangay tanod member shall be for three (3) years \n"
                      "which may be renewed unless earlier revoked for a valid cause.\n")
            elif initial.__contains__("job"):
                print("The Barangay Tanod shall: \n"
                      "*Protect the community form lawless forces and exhibit their interest in preventing crime.\n"
                      "*Keeping the entire barangay clean and safe is just a few of their tasks.\n")
            else:
                print("We do not get what you said. But we understood that you want to know about *Barangay Staff*, \n"
                      "to know more about Barangay Staff please enter *what is barangay staff*.\n")

        # SK COUNCILOR
        elif initial.__contains__(official[4]):
            if initial.__contains__(questions2[1]):
                print("To reach out to our SK Councilor, you may contact the number 09123456789 \n")
            elif initial.__contains__(questions2[2]):
                print("SK Councilor is the youth council. *It is a local government unit designed \n"
                      "to represent and address the concerns of the youth within the community.\n")
            elif initial.__contains__(questions2[3]):
                print("The SK Councillors are the following: \n"
                      "*Ms. Max Mayfield\n" 
                      "*Mr. Steve Harrington\n" 
                      "* Mr.Will Byers\n "
                      "* Mr.Mike Wheeler\n "
                      "* Ms.Robin Buckley\n "
                      "* Ms.Nancy Wheeler\n "
                      "* Mr.Jonathan Byers\n")
            elif initial.__contains__(questions2[4]):
                print("Barangay SK Councillors is located at the 4th Flr. At Barangay City Hall\n"
                      "of Barangay Dos, Bacoor City, Cavite\n ")
            elif initial.__contains__("term") or initial.__contains__("election"):
                print("The term of a Barangay Councilor in the Philippines lasts for three years.\n"
                      "* They are elected by the youth members of the barangay, \n" 
                      "usually age 15 to 30, and they serve as representatives of the youth sector.\n")
            elif initial.__contains__("job"):
                print("The SK have various responsibilities, including: \n"
                      "* Advocating for youth issues, initiating and implementing programs and projects \n"
                      "that benefit the youth. Participating in barangay council meetings.\n"
                      "and collaborating with other SK members and local officials to promote the welfare of the youth.\n")
            else:
                print("We do not get what you said. But we understood that you want to know about *SK Councilor*, \n"
                      "to know more about SK Councilor please enter * what is sk councilor *.\n")

        # SK CHAIRPERSON
        elif initial.__contains__(official[5]):
            if initial.__contains__(questions2[1]):
                print("To reach out on our SK chairperson, you may contact his office at  +63 87937432\n")
            elif initial.__contains__(questions2[2]):
                print("The SK Chairperson bridge the gap between the younger demographic and the barangay council,\n"
                      " advocating for youth-oriented programs, projects, and policies.\n")
            elif initial.__contains__(questions2[3]):
                print("The current barangay SK chairperson is Joaqin Ramos.\n")
            elif initial.__contains__(questions2[4]):
                print(
                    "The barangay SK Chairperson is located near the SK councilor office\n"
                    "at 4th floor of the Barangay hall of Barangay Dos.\n")
            elif initial.__contains__("term") or initial.__contains__("election"):
                print("The term for a Barangay SK chairperson only last for three years.\n")
            elif initial.__contains__("job"):
                print(
                    "The barangay SK chairperson serves as a dynamic leader \n"
                    "who represents the aspirations and concerns of the youth.\n")
            else:
                print("We do not get what you said. But we understood that you want to know about *SK Chairperson*\n"
                      " to know more about this topic, please enter *What is SK Chairperson*\n")

        # BARANGAY HALL
        elif initial.__contains__(place[1]):
            if initial.__contains__(questions2[1]):
                print("To reach out to the Barangay Hall regarding your concern simply contact via hotline 59852959.\n")
            elif initial.__contains__(questions2[2]):
                print("The barangay hall is where various administrative and public services \n"
                      "are provided to the residents of the barangay.\n")
            elif initial.__contains__(questions2[3]):
                print("For concerns or appointment to Barangay Hall just find our Barangay Clerk Sir Aldrin Calata.\n")
            elif initial.__contains__(questions2[4]):
                print("The Barangay Hall is located in Barangay Dos near Alfamart Dos beside Angels Burger.\n")
            elif initial.__contains__("when") or initial.__contains__("open"):
                print("Our barangay hall is open for concerns/problems from Monday to Friday, \n"
                      "from 7:00 AM and will be closing at 10:00PM. \n")
            else:
                print("We do not get what you said. But we understood that you want to know about *Barangay hall*, \n"
                      "to know more about this topic, please enter *what is barangay hall* \n")

        # BARANGAY POST OFFICE
        elif initial.__contains__(place[2]):
            if initial.__contains__(questions2[1]):
                print("The contact number of the barangay post office is: +632 837-6415\n")
            elif initial.__contains__(questions2[2]):
                print("A barangay post office is a postal service facility that serves in Barangay Dos. \n"
                      "A barangay post office can provide various services such as mail delivery, \n"
                      "parcel collection, postal ID issuance, and money order transactions. \n")
            elif initial.__contains__(questions2[3]):
                print("The employee that you can contact on our barangay post office is the Postmaster, Silvin Dela Cruz\n")
            elif initial.__contains__(questions2[4]):
                print("A barangay post office is located at the first floor inside the barangay hall.\n")
            elif initial.__contains__(questions2[5]) or initial.__contains__(questions2[6]):
                print("Our barangay post office will be open every Monday to Friday, \n"
                      "from 7:00 AM and will be closing at 10:00PM.\n")
            else:
                print("We do not get what you said. But we understood that you want to know about *Barangay Post Office*,\n"
                      "to know more about this topic, please enter *what is barangay post office*.\n")

        # BARANGAY COURT
        elif initial.__contains__(place[3]):
            if initial.__contains__(questions2[1]):
                print("To reach out to the Barangay Staffs regarding your concern\n"
                      "simply contact them via phone +639351431669\n")
            elif initial.__contains__(questions2[2]):
                print("Basketball courts are also important public spaces for interaction and recreation. \n"
                      "In some communities, they serve as venues for public festivities and gatherings.\n")
            elif initial.__contains__(questions2[3]):
                print("The employee that you can contact about our barangay court is \n"
                      "Barangay Councilor Kenneth Kyle Apolinar\n")
            elif initial.__contains__(questions2[4]):
                print("Barangay Court is located beside the Barangay Hall of Barangay Dos, Bacoor City, Cavite \n")
            elif initial.__contains__(questions2[5]) or initial.__contains__(questions2[6]):
                print("The Barangay Court is always open 8am to 5pm Monday to Sunday\n"
                      "and extended until 10pm if there is a Basketball League in the Barangay \n")
            else:
                print("We do not get what you said. But we understood that you want to know about BLINK, \n"
                      "to know more about this topic, please enter what is blink.\n")

        # BARANGAY HEALTH CENTER / BARANGAY CLINIC
        elif initial.__contains__(place[4]) or initial.__contains__(place[5]):
            if initial.__contains__(questions2[1]):
                print("To Reach out the Health Center or Clinic kindly call the Hotline 601-6969 \n")
            elif initial.__contains__(questions2[2]):
                print("A barangay clinic or center is a local healthcare facility \n"
                      "that provides primary medical services to residents, \n" 
                      "including consultations, basic treatment, maternal \n"
                      "and child health services and emergency response. \n")
            elif initial.__contains__(questions2[3]):
                print("The Doctor of the Clinic is Dr. Loraine Medina assisted by her Nurse Rowena San Diego \n")
            elif initial.__contains__(questions2[4]):
                print("The Barangay Health Center/ Clinic can be located at the right side of the Barangay hall.\n")
            elif initial.__contains__(questions2[5]) or initial.__contains__(questions2[6]):
                print("The Health Center/Clinic will be open at 7:00am and will be close at 5pm. \n")
            else:
                print("We do not get what you said. But we understood that \n"
                      "you want to know about *Barangay Health Center/Clinic*, \n"
                      "to know more about this topic, please enter *what is barangay Health Center/Clinic*. \n")

        # BARANGAY JUSTICE SYSTEM
        elif initial.__contains__(place[6]):
            if initial.__contains__(questions2[1]):
                print("To Reach out the Justice System kindly call the  Hotline 1137-0497\n")
            elif initial.__contains__(questions2[2]):
                print("The Barangay Justice System is administered at the village level \n"
                      "for the purpose of amicable settling of disputes through mediation, \n"
                      "conciliation or arbitration without resorting to Courts of Law.\n")
            elif initial.__contains__(questions2[3]):
                print("The members of Punong Barangay are: \n"
                      "Barangay Captain: John Godwin Tejuco\n"
                      "Barangay Kagawads or Barangay Councilors:\n"
                      "* Jennylle Fate Cebrian Adao \n"
                      "* Kenneth Kyle Tuñacao Apolinar \n"
                      "* Aldrin John M. Calata \n"
                      "* Princess Nicole Cunanan Dizon \n"
                      "* Mary Joy Arańo Landicho \n"
                      "* Abdullah Balines Tidoy \n"
                      "* Raeann Collene Vasallaje Tinamisan \n")
            elif initial.__contains__(questions2[4]):
                print(
                    "The Barangay Justice System of Barangay Dos is located in the first floor \n"
                    "of Barangay Hall beside the Barangay Post Office\n")
            elif initial.__contains__(questions2[5]) or initial.__contains__(questions2[6]):
                print("The Justice System will be open at 7:00am and will be close at 6pm.\n")
            else:
                print(
                    "We do not get what you said. But we understood that you want to know about *Justice System*, \n"
                    "to know more about this topic, please enter *what is justice system*.\n")

        else:
            print("I cannot understand what you have said. Please try again. \n"
                  "If it is still not working, try making all of your words in lowercase letters. \n")

# START BOT
print("Hi, I am BLINK. I am a chatbot created for Barangay Dos, \n"
      "and I am here to help and guide you to get the information you needed on the barangay. \n")
introductions(initial)