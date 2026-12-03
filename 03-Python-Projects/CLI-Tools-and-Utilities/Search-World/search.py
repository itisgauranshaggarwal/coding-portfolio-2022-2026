import wikipedia 

def functionn():
    query = input("\n\nEnter your query: ")

    try:    
     query = query.replace("what are","")
     query = query.replace("what is","")
     query = query.replace("who are","")
     query = query.replace("who is","")
     result = wikipedia.summary(query, sentences = 5) 

     print('\n\n'+result) 

    except Exception as e:
     print("Error: Your query is not in my database.\n"
           'Or\n'
           'Error: Check Your Network Connection and try again.')
     
while True:
    functionn()
