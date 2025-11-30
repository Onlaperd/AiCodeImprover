import React, { useEffect, useState } from "react";



const ChatHistory = ({isOpen, chatHistory}) => {
    const getIdHistory = async (id) => {
        const response = await fetch(`http://localhost:8000/sessions/get?session_id=${encodeURIComponent(id)}`, {
            method: "GET",
            headers: {
                "Content-Type": "application/json",
            },
        })
        const data = await response.json()
        chatHistory(data)
    }
    const [history , setHistory] = useState([])
    useEffect(() => {
        const fetchHistory = async () => {
            try {
                const response = await fetch("http://localhost:8000/sessions/get-all", {
                    method: "GET",
                    headers: {
                        "Content-Type": "application/json",
                    },
                });
                const sessions = await response.json();
                setHistory(sessions.sessions.sessions); 
                console.log(sessions.sessions.sessions);
            } catch (error) {
                console.error("Fetch error:", error);
            }
        };

        fetchHistory();
    }, []);
    return (
        <div className={`history ${isOpen ? "" : "d-none"} flex flex-wrap flex-col gap`}>
            {
                history.map((el) => {
                    return <span className="p-3 hover:bg-slate-200 hover:border hover:border-black cursor-pointer " onClick={()=>{getIdHistory(el.id)}}>{el.id}</span>
                })
            }
        </div>
        
    )
}

export default ChatHistory