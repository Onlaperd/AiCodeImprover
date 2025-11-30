import React from "react";

const IntroMsg = () => {
    return (
    <div className="intro-msg absolute top-1/3 left-1/2 transform -translate-x-1/2 flex align-center justify-center flex-col gap-8 w-max ">
            <h1 className="text-4xl text-purple-800">Welcome to some chat with AI Agent</h1>
            <p className="text-center text-1xl text-purple-700">Make any question you wonder about, let's get started! </p>
        </div>
    );
}

export default IntroMsg;