import "./App.css";
import LCPTGif from "./assets/LCPT.gif";

function App() {
  return (
    <>
      <div>
        <img src={LCPTGif} alt="LCPT GIF" />
      </div>
      <div className="messages-container">
        <div className="chat-bubble">Hello, I am Jarvis.</div>
        <div className="chat-bubble outgoing">Systems online, sir.</div>
      </div>
      <input
        type="text"
        className="chat-input"
        placeholder="Ask J.A.R.V.I.S."
      />
    </>
  );
}

export default App;
