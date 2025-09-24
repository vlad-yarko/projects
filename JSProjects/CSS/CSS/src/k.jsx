{/*<header>*/}
{/*    <h1>Our staff</h1>*/}
{/*    <nav>*/}
{/*        <a href='#profile1'>Joe</a>*/}
{/*        <a href='#profile2'>Matt</a>*/}
{/*        <a href='#profile3'>Jane</a>*/}
{/*    </nav>*/}
{/*</header>*/}
{/*<main>*/}
{/*    <article id={`profile1`} className='card'>*/}
{/*        <figure>*/}
{/*            <img src={person} alt='Profile1' width={500} height={500}/>*/}
{/*            <figcaption>profile1</figcaption>*/}
{/*        </figure>*/}
{/*        <p><q>I code</q></p>*/}
{/*    </article>*/}
{/*    <article id={`profile2`} className='card'>*/}
{/*        <figure>*/}
{/*            <img src={person} alt='Profile2' width={500} height={500}/>*/}
{/*            <figcaption>profile2</figcaption>*/}
{/*        </figure>*/}
{/*        <p><q>I code</q></p>*/}
{/*    </article>*/}
{/*    <article id={`profile3`} className='card'>*/}
{/*        <figure>*/}
{/*            <img src={person} width={500} height={500}/>*/}
{/*            <figcaption>profile3</figcaption>*/}
{/*        </figure>*/}
{/*        <p><q>I code</q></p>*/}
{/*    </article>*/}
{/*</main>*/}
{/*<footer>*/}
{/*    <p>&copy; Acme Co.</p>*/}
{/*</footer>*/}


/*@import url('https://fonts.googleapis.com/css2?family=Nunito&display=swap');*/

/*html {*/
/*    font-size: clamp(1.5rem, 5vh, 3rem);*/
/*}*/

/** {*/
/*    margin: 0;*/
/*    padding: 0;*/
/*    box-sizing: border-box;*/
/*}*/

/*:root {*/
/*    --BGCOLOR: blue;*/
/*}*/

/*html {*/
/*    scroll-behavior: smooth;*/
/*}*/

/*#root {*/
/*    font: 1.5rem "Nunito", sans-serif;*/
/*    min-height: 100vh;*/

/*    background-color: var(--BGCOLOR);*/
/*    background-image: radial-gradient(red, gold);*/
/*    display: flex;*/
/*    flex-direction: column;*/
/*}*/

/*img {*/
/*    display: block;*/
/*    max-width: 100%;*/
/*    height: auto;*/

/*}*/

/*header, footer {*/
/*    position: sticky;*/
/*    background-color: red;*/
/*    color: white;*/
/*    text-align: center;*/
/*}*/

/*header {*/
/*    top: 0;*/
/*}*/

/*footer {*/
/*    bottom: 0;*/
/*}*/

/*main {*/
/*    flex-grow: 1;*/
/*    display: flex;*/
/*    flex-direction: column;*/
/*    align-items: center;*/
/*    gap: 1.5rem;*/
/*    padding: 1rem;*/
/*}*/

/*nav {*/
/*    background-color: orange;*/
/*    padding: 0.5rem;*/
/*    display: flex;*/
/*    justify-content: space-evenly;*/

/*}*/

/*nav a:any-link {*/
/*    color: black;*/
/*}*/

/*nav :is(a:hover, a:focus) {*/
/*    color: green;*/
/*}*/

/*.card {*/
/*    scroll-margin-top: 8rem;*/
/*    width: min(100%, 350px);*/
/*    background-color: gray;*/
/*    border: 2px solid black;*/
/*    border-radius: 15px;*/
/*    padding: 1rem;*/
/*    display: flex;*/
/*    flex-direction: column;*/
/*    align-items: center;*/
/*    box-shadow: 5px 5px 15px rgba(0,0,0,0.5);*/
/*}*/

/*.card:target {*/
/*    background-color: yellow;*/
/*}*/

/*.card figure {*/
/*    display: flex;*/
/*    flex-direction: column;*/
/*}*/

/*.card img {*/
/*    border: 2px double black;*/
/*    border-radius: 50%;*/
/*}*/

/*.card figcaption {*/
/*    font-weight: bolder;*/
/*    font-size: 2rem;*/
/*    margin: 1rem;*/
/*    text-align: center;*/

/*}*/

/*@media screen and (min-width: 576px) {*/
/*    main {*/
/*        justify-content: center;*/
/*        flex-direction: row;*/
/*        flex-wrap: wrap;*/
/*        padding: 1rem;*/
/*    }*/
/*    .card {*/
/*        width: min(100%, 400px)*/
/*    }*/
/*    .card:last-child {*/
/*        order: -1*/
/*    }*/
/*}*/

/*@media screen and (min-width: 768px) {*/
/*    nav {*/
/*        display: none;*/
/*    }*/
/*    .card {*/
/*        width: min(100%, 325px)*/
/*    }*/
/*    .card figure {*/
/*        flex-direction: column-reverse;*/
/*    }*/
/*    .card caption {*/
/*        margin: 0.1em 0;*/
/*    }*/
/*    .card p {*/
/*        margin-top: 1rem;*/
/*    }*/
/*}*/

/*@media screen and (min-width: 992px) {*/
/*    .card {*/
/*        width: min(100%, 400px);*/

/*    }*/
/*    .card:nth-child(2) {*/
/*        order: -1*/
/*    }*/

/*}*/

/*@media screen and (min-width: 1200px) {*/
/*    .card {*/
/*        width: min(calc(33% - 1rem), 500px)*/
/*    }*/
/*}*/


/*@media screen and (max-height: 425px) and (min-aspect-ratio: 7/4) {*/
/*    h1 {*/
/*        font-size: 1.5rem;*/
/*    }*/
/*    nav {*/
/*        display: none;*/
/*    }*/
/*    main {*/
/*        flex-direction: row;*/
/*        flex-wrap: nowrap;*/
/*        justify-content: space-evenly;*/
/*        align-items: stretch;*/
/*    }*/
/*    .card {*/
/*        width: min(calc(33% - 0.5rem), 200px);*/
/*    }*/
/*    .card figcaption, .card.p {*/
/*        font-size: 1.25rem;*/
/*    }*/
/*}*/

/*img:not([alt]) {*/
/*    border: 5px purple dashed;*/
/*}*/

/*.card figure figcaption::first-letter {*/
/*    text-transform: uppercase;*/
/*}*/

/*!*.card figure figcaption::before {*!*/
/*!*    content: 'Hello ';*!*/
/*!*    color: red*!*/
/*!*}*!*/

/*!*.card figure figcaption::after {*!*/
/*!*    content: ' hello';*!*/
/*!*    color: red*!*/
/*!*}*!*/