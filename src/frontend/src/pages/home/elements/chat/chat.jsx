import React , { useState , useRef, useEffect } from "react";
import IntroMsg from "../intro-msg/intro-msg";
import Input from "../input/input";
import Message from "../message/message";
import Prism from "prismjs";
import "prismjs/components/prism-javascript";
import "prismjs/themes/prism-tomorrow.css"; 

const launchReviewCycle = async (prompt) => {
    const formatedMessage = {prompt: prompt}
    const jsonedMessage = JSON.stringify(formatedMessage)
    console.log(jsonedMessage , formatedMessage)

    try{const response = await fetch("http://localhost:8000/agent/run-cycle", {
        body: jsonedMessage,
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
    })
    const data = await response.json()
    return data.response
    } catch(e){
        return "Cycle failed!"
    }
}

function formatText(text) {
    if(text === "..."){
        return "..."
    }

    const parts = text.split("```");


    return parts.map((part, i) => {
        if (i % 2 === 1) {
            return (
                <pre
                    key={i}
                    className="my-3 p-3 border border-gray-700 bg-[#1e1e1e] text-white overflow-auto w-full"
                >
                    <code 
                        className="language-javascript"
                        dangerouslySetInnerHTML={{ __html: Prism.highlight(part, Prism.languages.javascript, "javascript") }}
                    ></code>
                </pre>
            );
        }
        let lines = part.split("\n");

        const parsed = lines.map((line, index) => {
            // ### Headers
            if (line.startsWith("---")){
                return <hr className="border-black w-10/12" />
            }
            if (line.startsWith("### ")) {
                return <h3 key={index} className="text-lg font-bold my-2">{line.slice(4)}</h3>;
            }

            if (line.startsWith("## ")) {
                return <h2 key={index} className="text-xl font-bold my-2">{line.slice(3)}</h2>;
            }

            if (line.startsWith("# ")) {
                return <h1 key={index} className="text-2xl font-bold my-2">{line.slice(2)}</h1>;
            }

            if (line.trim().startsWith("- ")) {
                return <li key={index} className="ml-6 list-disc">{line.trim().slice(2)}</li>;
            }

            line = line.replace(
                /`([^`]+)`/g,
                (m, code) => `<code class=" px-1 rounded">${code}</code>`
            );

            line = line.replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>");

            line = line.replace(/\*(.+?)\*/g, "<em>$1</em>");

            return (
                <p
                    key={index}
                    className="my-1"
                    style={{
                        whiteSpace: "pre-wrap",
                        overflowWrap: "anywhere",
                        wordBreak: "break-word",
                    }}
                    dangerouslySetInnerHTML={{ __html: line }}
                />
            );
        });

        return parsed;
    });
}




const Chat = ({openedChat , newSessionId}) => {
    let msgBox = useRef(null)
    let [messages, setMessages] = useState([]);
    let [session_id , setSession_id] = useState(null);
    let bottomRef = useRef(null)
    useEffect(() => {
        bottomRef.current?.scrollIntoView({ behavior: "smooth" });
    }, [messages]);


    useEffect(()=>{
        setSession_id(newSessionId)
        console.log(session_id)
    }, [newSessionId])

    useEffect(()=>{
        setMessages(openedChat)
        console.log(openedChat , "You can see what it is", messages)
    }, [openedChat])


    const sendResponse = async (userMessage) => {
        let currentSessionId = session_id; 
        const formatedMessage1 = {prompt: userMessage}
        const jsonedMessage1 = JSON.stringify(formatedMessage1)
        if (!session_id) {

            
            console.log(jsonedMessage1)
            const title = await fetch("http://localhost:8000/agent/generate-title", {
                body: jsonedMessage1,
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
            })
            const madeTitle = await title.json()
            currentSessionId = madeTitle.response;
            setSession_id(currentSessionId)
        }
        const formatedMessage2 = {prompt: userMessage, session_id: currentSessionId}
        const jsonedMessage2 = JSON.stringify(formatedMessage2)
        console.log(jsonedMessage2 , formatedMessage2)

        const response = await fetch("http://localhost:8000/agent/generate", {
            body: jsonedMessage2,
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
        })
        const data = await response.json()
        console.log(data)
        return data.response
    }


    const CreateInputs = async (newMessage , cycle) => {
        console.log(newMessage , cycle)
        setMessages(prevMessages => ([
            ...prevMessages,
            {id: crypto.randomUUID(), sender: "user", Time: Date.now().toString() , text: newMessage, ready: false, to: false}
        ]));
        setMessages(prevMessages => ([
            ...prevMessages,
            {id: crypto.randomUUID(), sender: "bot", Time: Date.now().toString() , text:"...", ready: false, to: false}
        ]))
                
        const botReply = cycle ? await launchReviewCycle(newMessage) : await sendResponse(newMessage)

        setMessages(prev => {
            const newMessages = [...prev];
            newMessages[newMessages.length - 1] = {
                ...newMessages[newMessages.length - 1],
                text: botReply,
                ready: "Y",
                to: newMessage
            };
            console.log(newMessages)
            return newMessages;
        });
    }


    return (
        <div className="chat-container w-full h-full flex items-center justify-center relative">
            {messages.length === 0  ? (
               <IntroMsg />
            ): (null)}
            <Input  onInput={CreateInputs} />
            <div className="messages relative w-5/12 h-5/6 overflow-y-auto bottom-8 flex flex-col gap-y-6" ref={msgBox}>
                {
                    messages.map(({ text , Time , sender, ready , to, id}) => (
                        <Message text={sender === "bot" ? formatText(text) : text} sender={sender} Time={Time} key={id} ready={ready} to={to} launchCycle={CreateInputs}/>
                    ))
                }
                <div ref={bottomRef} />
            </div>
        </div>
    );
}
export default Chat;