import React, { useState , useRef } from "react";

const formatTime = (time) => {
    const date = new Date(Number(time));

    const hours = date.getHours().toString().padStart(2, "0");
    const minutes = date.getMinutes().toString().padStart(2, "0");

    return `${hours}:${minutes}`;
};

const Message = ({ text, sender , Time , ready, to, launchCycle }) => {
    const [btnStatus, setBtnStatus] = useState(false)
    
    return (
        <div className={`meassage-wrapper flex gap-y-1 flex-col relative ${to ? "w-full" : ""} ${sender === 'user' ? 'ml-auto items-end' : ' mr-auto items-start'}`}>
            <div className={`byWhom relative w-max flex flex-row-reverse items-center gap-1 justify-center`}>
                <span className="text-sm">{sender === "user" ? "You :" : "AI :"}</span>
                <img className="w-6 h-6 p-1 border border-black" src={sender === "user" ? "/userPhoto.png" : "/aiPhoto.png"} alt="" />
            </div>
            <div className={`message ${sender === 'user' ? 'bg-purple-200 ml-auto text-right-important' : 'bg-purple-300 mr-auto text-left-important'} p-5  rounded-xl w-full flex items-end relative flex-col h-max ${sender === "user" ? "rounded-tr-none" :"rounded-tl-none"}  ${ready === "Y" ? "pb-12" : ""}`}>
                <p className={`w-full h-max break-words ${text === "..." ? "animation-threeDots" : ""}`}>{text === "..." ? "" : text}</p>
                <button className={`cycleOpen absolute bottom-2 left-5 bg-violet-400 p-2 text-xs transition-all duration-150 ${ready == "Y" ? "" : "d-none"} rounded-md  duration-200 transition-all hover:text-stone-100 hover:bg-violet-500`} disabled={btnStatus} onClick={async ()=>{ setBtnStatus(true); await launchCycle(to , true); setBtnStatus(true)}} >Generate with review cycle instead</button>
                <p className ={`text-slate-500 select-none text-xs absolute ${sender === "user" ? "left-3" : "right-3"} bottom-1`}>{formatTime(Time)}</p>
            </div>
        </div>

    )
}

export default Message;