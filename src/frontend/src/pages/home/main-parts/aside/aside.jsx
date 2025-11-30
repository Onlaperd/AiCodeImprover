import React , {useState}  from "react";
import ChatHistory from "../../elements/history/history";
const Aside = ({isOpen , setIsOpen, chatHistory}) => {
    const [historyOpen , setHistoryOpen] = useState(false)

    return (
        <aside className={` bg-purple-300 h-full transition-all duration-150 relative left-0 transform py-2 px-2 border-r-2 border-black ${isOpen ? "w-3/12" : "aside"} flex flex-col-reverse justify-between`}>
            <div className="close-btn w-max cursor-pointer transition-all duration-150 hover:bg-gray-200 absolute right-3 top-1 p-2 rounded-md" onClick={(e) => {setIsOpen(!isOpen); console.log(isOpen)}}><img className={`transition-all duration-100 ${isOpen ? "rotate-180" : "rotate-0"}`}  src="/opener.svg" alt="" /></div>
            <div className={`new-chat ${isOpen ? "" : "d-none"} w-full flex items-center justify-center gap-2 cursor-pointer duration-150 p-3 bg-slate-100 hover:bg-opacity-70 border bg-opacity-100 border-gray-600 rounded-lg`}>
                <img src="/newChat.png" alt="" />
                <a href="/">Create new chat!</a>
            </div>
            <div className={`chat-history left-0 w-full top-10 relative max-h-96 ${isOpen ? "" : "d-none"} overflow-auto bg-purple-400`}>
                <div className=" w-full operates flex gap-3 items-center cursor-pointer  select-none relative" onClick={() => {setHistoryOpen(!historyOpen)}}>
                    <span className="text-lg ">Chat history </span>
                    <div className="h-2 w-2"><img className={`arrow h-full w-full text-gray-500 text-base duration-75 transition-all ${historyOpen ? "rotate-90" : "rotate-0"} flex items-center justify-center`} src="/arrow.png" /></div>
                </div>
                <ChatHistory isOpen={historyOpen} chatHistory={chatHistory}/>
            </div>
        </aside>
        
    )
}
export default Aside;