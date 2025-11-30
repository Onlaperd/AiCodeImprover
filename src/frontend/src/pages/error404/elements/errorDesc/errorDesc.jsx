import React from "react";

const ErrorDesc = () => {
    let route = window.location.href.split("/")
    route.splice(0,3)
    console.log(route.join("/"))
    return (
        <span className="text-xl">
            There is nothing on Route {"/" + route.join("/")}, try to get on existing / route
        </span>
    )
}

export default ErrorDesc