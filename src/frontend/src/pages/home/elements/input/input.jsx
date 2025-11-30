import React , { useRef } from "react";

const Input = ({ onInput }) => {
    const inputRef = useRef(null);
    const sendBtn = useRef(null);

    const disableBtn = () => {
        sendBtn.current.classList.add("bg-gray-400-important")
        sendBtn.current.disabled = true;
    }
    const EnableBtn = () => {
        sendBtn.current.classList.remove("bg-gray-400-important")
        sendBtn.current.disabled = false;
    }
    return (
        <div className="input-cont absolute bottom-10 left-0 right-0 mx-auto w-full justify-center flex">
            <form onSubmit={async (e) => { e.preventDefault(); if(inputRef.current.value.trim() !== ""){ disableBtn() ; await onInput(inputRef.current.value , false);inputRef.current.value = ""; EnableBtn() }}} className="w-6/12 relative z-20">
                <input type="text" ref={inputRef} className="input-box w-full h-max border-gray-600 border-2 focus-visible:outline-none rounded-lg px-4 py-2 overflow-hidden" placeholder="Type your message..."/>
                <button ref={sendBtn} className={`absolute right-0 h-full p-4 rounded-md rounded-tr-lg rounded-br-lg  text-center bg-purple-500 flex items-center justify-center top-0 transition-all duration-300 hover:bg-purple-700 text-white`}>{">"}</button>
            </form>
        </div>
    )
}

export default Input;