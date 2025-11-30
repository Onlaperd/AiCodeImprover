import React from "react";
import { RouterProvider }from "react-router-dom";
import router from "./router.jsx";
import ReactDOM from "react-dom/client";
import "./index.css";

const App = ()=>{
    return (
        <RouterProvider router={router} />
    )

}

const root = document.getElementById("root")
root.classList.add("w-full", "h-full");
const reactRoot = ReactDOM.createRoot(root);
reactRoot.render(<App />);