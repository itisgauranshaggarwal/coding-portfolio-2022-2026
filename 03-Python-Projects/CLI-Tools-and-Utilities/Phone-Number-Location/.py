from time import time

def tperror(prompt):
    global inwords

    words = prompt.split()
    error = 0

    for i in range(len(inwords)):
                   if i in (0, len(inwords)-1):
                           if inwords[i] == words[i]:
                                   continue
                           else:
                                   error = error + 1
                   else:
                           if inwords[i] == words[i]:
                                   if(inwords[i+1] == words[i+1] & (inwords[i-1] == words[i-1])):
                                           continue
                                   else:
                                           error += 1
                           else:
                                   error += 1
                   return error
    
def speed(inprompt, stime, etime):
        global time
        global inwords

        inwords = inprompt.split()
        twords = len(inwords)
        speed = twords / time

        return speed

def elapsedtime(stime,etime):
        time = etime - stime
        return time

if __name__ == '__main__':
        prompt = '1. Artificial intelligence (AI) is a field of computer science that focuses on creating intelligent machines capable of performing tasks that typically require human intelligence. AI systems are designed to learn from data, recognize patterns, and make decisions or predictions based on that information. These systems can be found in various applications, such as virtual assistants, autonomous vehicles, and recommendation algorithms. AI has the potential to revolutionize many industries and improve our daily lives by automating processes, enhancing productivity, and solving complex problems.'
        print('Type this:- ',prompt)

        input("pressENter when you are ready to check your speed!!!")

        stime = time()
        inprompt = input()
        etime = time()

        time = round(elapsedtime(stime,etime),2)
        speed = speed(inprompt,stime,etime)
        error = tperror(prompt)

        print('Total time elapsed: ', time, 'seconds')
        print('Your average typing speed was ',error, 'errors')
        print('with the total of ',error, 'errors')
