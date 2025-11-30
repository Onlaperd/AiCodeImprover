import React from 'react';
import { Helmet } from 'react-helmet';
import Chat from '../elements/chat/chat';
import Main from '../main-parts/main/main';

const Home = () => {
    return (
        <>
            <Helmet>
                <title>AI Agent Frontend</title>
                <meta name="description" content="AI Agent Frontend Application" />
            </Helmet>
            <div className="home w-full h-full ">
                <Main />
            </div>
        </>
    );
}

export default Home;