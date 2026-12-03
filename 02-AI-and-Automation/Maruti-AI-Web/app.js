const btn = document.querySelector('.talk');
const content = document.querySelector('.content');

function speak(sentence) {
    const text_speak = new SpeechSynthesisUtterance(sentence);

    text_speak.rate =  1;
    text_speak.pitch = 1;

    window.speechSynthesis.speak(text_speak);
}

function wishMe() {
    var day = new Date();
    var hr = day.getHours();

    if(hr >= 0 && hr < 12) {
        speak("Good Morning Boss");
    }

    else if(hr == 12) {
        speak("Good noon Boss");
    }

    else if(hr > 12 && hr <= 17) {
        speak("Good Afternoon Boss");
    }

    else {
        speak("Good Evening Boss");
    }
}

window.addEventListener('load', ()=>{
    speak("Activating Maruti");
    speak("Going online");
    wishMe();
    speak("What can I do for you today sir?");
})


const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
const recognition = new SpeechRecognition();

recognition.onresult = (event) => {
    const current = event.resultIndex;
    const transcript = event.results[current][0].transcript;
    content.textContent = transcript;
    speakThis(transcript.toLowerCase());
}

btn.addEventListener('click', ()=>{
    recognition.start();
})

function speakThis(message) {
    const speech = new SpeechSynthesisUtterance();

    speech.text = "I did not understand what you said please try again";

    // Maruti's own introduction //

    if(message.includes('hey Maruti') || message.includes('hello')) {
        const finalText = "Hello Boss, what can I do for you today?";
        speech.text = finalText;
    }

    else if(message.includes('how are you Maruti') || message.includes('how are you')) {
        const finalText = "I am fine boss tell me how can i help you today";
        recognition.start();
        speech.text = finalText;
    }

    else if(message.includes('who are you maruti') || message.includes('hu r u')) {
        const finalText = "I am Maruti, An ai model made by Gauransh Agarwal to help him with his work. I can do many things wich were designed according to him to increase his efficiency. What do you want be to do now, sir";
        recognition.start();
        speech.text = finalText;
    }

    else if(message.includes('your name')) {
        const finalText = "My name is Maruti";
        speech.text = finalText;
    }

    // intro ended and about gauransh and his own commands start//

    else if(message.includes(' who is gauransh agarwal')) {
        const finalText = "Gauransh Aggarwal is my inventor. He is 12 years old. He invented me on 3 of december twenty twentythree";
        speech.text = finalText;
    }

    else if(message.includes('my birthday')) {
        const finalText = "Your Birthday is on 20th February, Sir";
        speech.text = finalText;
    }

    else if(message.includes("mother's birthday")) {
        const finalText = "Your mother's birthday is on 29th June, Sir";
        speech.text = finalText;
    }

    else if(message.includes("father's birthday")) {
        const finalText = "Your father's birthday is on 21st Spetember, Sir";
        speech.text = finalText;
    }

    else if(message.includes("brother's birthday")  || message.includes("hriday's birthday")) {
        const finalText = "Your brother's birthday is on 6th January, Sir";
        speech.text = finalText;
    }



    else if(message.includes('your inventor')) {
        const finalText = "My inventor is Gauransh Agarwal";
        speech.text = finalText;
    }

    // intro 2 ended //
    // some open and close commands //

    else if(message.includes('get lost maruti')) {
        const finalText = "I'm sorry for any thing that made you angry towards me. I am an AI model to help my user with their work. Plz tell me how can Ihelp you today? Sir";
        speech.text = finalText;
    }

    else if(message.includes('open google')) {
        window.open("https://google.com", "_blank");
        const finalText = "Opening Google";
        speech.text = finalText;
    }

    else if(message.includes('go to sleep')) {
        const finalText = "Going to sleep mode sir, meet you next time bye";
        window.close("http://127.0.0.1:5500/htht.html",);
        speech.text = finalText;
    }

    else if(message.includes('open insta')) {
        window.open("https://instagram.com", "_blank");
        const finalText = "Opening instagram";
        speech.text = finalText;
    }

    else if(message.includes('open my ai') || message.includes('open my ai')) {
        window.open("https://bard.google.com/", "_blank");
        const finalText = "Opening Artificial intellegence - Google Bard";
        speech.text = finalText;
    }

    else if(message.includes('open my youtube channel')) {
        window.open("https://www.youtube.com/channel/UCvoUaWk3c3X8hahIZANMg1A", "_blank");
        const finalText = "Opening Your Youtube Channel";
        speech.text = finalText;
    }

    else if(message.includes('what is') || message.includes('who is') || message.includes('what are') || message.includes('who')) {
        window.open(`https://www.google.com/search?q=${message.replace("search google", "")}`, "_blank");
        const finalText = "This is what i found on internet regarding " + message;
        speech.text = finalText;
    }

    else if(message.includes('wikipedia')) {
        window.open(`https://en.wikipedia.org/wiki/${message.replace("in wikipedia", "")}`, "_blank");
        const finalText = "This is what i found on wikipedia regarding " + message;
        speech.text = finalText;
    }

    else if(message.includes('in bird')) {
        window.open(`https://bard.google.com/chat/1ba70519b7dd7e4esearch?q=${message.replace("in bird", "")}`, "_blank");
        const finalText = "This is what i found on google bard regarding " + message;
        speech.text = finalText;
    }

    //open close ended //
    // some other commands //

    else if(message.includes('time in hisar')) {
        const time = new Date().toLocaleString(undefined, {hour: "numeric", minute: "numeric"})
        const finalText = time;
        speech.text = finalText;
    }

    else if(message.includes('date today')) {
        const date = new Date().toLocaleString(undefined, {month: "short", day: "numeric"})
        const finalText = date;
        speech.text = finalText;
    }

    else if(message.includes('open calculator')) {
        window.open('Calculator:///')
        const finalText = "Opening Calculator";
        speech.text = finalText;
    }

    else if(message.includes('open whatsapp')) {
        window.open('Whatsapp:///')
        const finalText = "Opening Whatsapp";
        speech.text = finalText;
    }

    else if(message.includes('open word')) {
        window.open('Word:///')
        const finalText = "Opening word";
        speech.text = finalText;
    }

    else if(message.includes('open powerpoint')) {
        window.open('PowerPoint:///')
        const finalText = "Opening Powerpoint";
        speech.text = finalText;
    }

    else if(message.includes('open paint')) {
        window.open('Paint:///')
        const finalText = "Opening Whatsapp";
        speech.text = finalText;
    }

    else if(message.includes('open edge')) {
        window.open("C:\ProgramFiles(x86)\Microsoft\Edge\Application\msedge.exe", "_blank");
        const finalText = "Opening Microsoft Edge";
        speech.text = finalText;
    }

    else if(message.includes('smash car')) {
        window.open('https://poki.com/en/g/smash-karts')
        const finalText = "Opening smash karts - Have fun !";
        speech.text = finalText;
    }

    else if(message.includes('open my on calculator')) {
        window.open('https://gauransh2020.netlify.app/')
        const finalText = "Opening your own Calculator";
        speech.text = finalText;
    }

    else if(message.includes('open my songs playlist')) {
        window.open('https://www.youtube.com/playlist?list=PLT6PV0ED-7QgffEprudb1Oj09KK5KNZJV')
        const finalText = "Opening your songs playlist";
        speech.text = finalText;
    }

    else if(message.includes('open notepad')) {
        window.open('http://127.0.0.1:5500/other%20websites/marutiii.html')
        const finalText = "Opening Temporary Notepad - Remember closing this tab will delete the text inside it.";
        speech.text = finalText;
    }
    
    else {
        window.open(`https://www.google.com/search?q=${message.replace("on google", "")}`, "_blank");
        const finalText = "I found some information for " + message;
        speech.text = finalText;
    }
}
// thankyou for visiting , bye //