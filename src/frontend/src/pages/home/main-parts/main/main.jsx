import React , {useEffect, useState} from "react";
import Chat from "../../elements/chat/chat";
import Aside from "../aside/aside";


const Main = () => {
    const [settedHistory, setSettedHistory] = useState([]);
    const [newSessionId , setNewSessionId] = useState(false)

    function extractChatHistoryHHMM(sessionData) {
        const events = sessionData.session.events || [];

        let lastUserMessage = null;

        setNewSessionId(sessionData.session.id)

        const extracted = events
            .filter(event => event.content && event.content.parts)
            .map(event => {
                const date = new Date(event.timestamp * 1000);
                const text = event.content.parts.map(part => part.text || "").join("\n")
                const sender = event.author === "user" ? "user" : "bot"
                let to = false

                sender === "user" ? lastUserMessage = text : to = lastUserMessage ;

                return {
                    id: crypto.randomUUID(),
                    Time: date,
                    sender: sender,
                    text: text,
                    ready: sender === "bot" ? "Y" : true,
                    to: to,
                };
            });

        setSettedHistory(extracted);
    }

    useEffect(() => {
        console.log("Updated chat history:", settedHistory);
    }, [settedHistory]);
    const [isOpen, setIsOpen] = useState(false);
    return (
        <main className="main h-full w-full flex flex-nowrap overflow-hidden">
            <Aside isOpen={isOpen} setIsOpen={setIsOpen} chatHistory={extractChatHistoryHHMM}/>
            <Chat openedChat={settedHistory} newSessionId={newSessionId}/>
        </main>
    );
}

export default Main;