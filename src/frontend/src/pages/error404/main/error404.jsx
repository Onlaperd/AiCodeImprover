import React from "react";
import ErrorDesc from "../elements/errorDesc/errorDesc";
import ErrorImg from "../elements/errorImg/errorImg";
import ErrorText from "../elements/errorText/errorText";

const Error404 = () => {
    return (
        <main className="flex items-center justify-center flex-wrap flex-col h-svh gap-3">
            <ErrorImg/>
            <ErrorText/>
            <ErrorDesc/>
        </main>
    )
}

export default Error404