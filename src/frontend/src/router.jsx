import React from "react";
import ReactDOM from "react-dom/client";
import { createRoutesFromElements , createBrowserRouter, Route } from "react-router-dom";
import Home from "./pages/home/main/home";
import Error404 from "./pages/error404/main/error404";

const router = createBrowserRouter(
    createRoutesFromElements(
        <>
            <Route path="/" element={<Home />}></Route>
            <Route path="*" element={<Error404/>}></Route>
        </>
    )
);

export default router;
