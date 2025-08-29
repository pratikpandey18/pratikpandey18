print("Welcome to the Loan Eligiblity Checking System.. ")
Pan_no = input("Enter a pan card no.:")
Mobile_no = int(input("Enter a mobile number:"))

def check_credit_score():
    print("credit Score and there loan eligiblity")

    try:
        credit_score = int(input("Enter a credit Score (300- 850):"))

        if credit_score < 300 or credit_score > 850:
            print("Pls enter a credit score between 300 to 850")
        elif credit_score >= 750:
            print("Excellent credit score - You are eligible for loan")
        elif credit_score >= 700:
            print("Good credit score - You are eligible for loan")
        elif credit_score >= 650:
            print("fair credit score - You are may be eligible for loan but higher interest")
        elif credit_score >= 600:
            print("poor credit score - You are not eligible for loan")
        else:
            print("Very Poor Credit Score - You are not eligible for loan")

    except ValueError:
        print("Invalid input pls enter a numberic value..")
        
print(f"Pan_no: {Pan_no}")
print(f"Mobile_no: {Mobile_no}")
check_credit_score()
