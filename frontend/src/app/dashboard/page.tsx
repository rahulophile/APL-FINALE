"use client";

import StadiumHeatmap from "@/components/StadiumHeatmap";
import AgentFeed from "@/components/AgentFeed";
import EmergencyPanel from "@/components/EmergencyPanel";
import GateStatus from "@/components/GateStatus";
import SimulatorControls from "@/components/SimulatorControls";
import WeatherWidget from "@/components/WeatherWidget";
import CapacityGauge from "@/components/CapacityGauge";
import ChatCommand from "@/components/ChatCommand";

export default function Dashboard() {
  return (
    <div style={{ display: "flex", flexDirection: "column", gap: "32px", padding: "40px", maxWidth: "1600px", margin: "0 auto" }}>
      
      {/* Header Section */}
      <header style={{ 
        display: "flex", 
        justifyContent: "space-between", 
        alignItems: "center",
        borderBottom: "1px solid var(--border-color)",
        paddingBottom: "24px"
      }}>
        <div style={{ display: "flex", alignItems: "center", gap: "16px" }}>
          {/* Logo / Icon */}
          <div style={{ 
            width: "48px", height: "48px", 
            background: "linear-gradient(135deg, var(--google-blue), var(--google-green))",
            borderRadius: "12px",
            display: "flex", alignItems: "center", justifyContent: "center",
            boxShadow: "0 4px 12px rgba(66, 133, 244, 0.4)"
          }}>
            <span style={{ fontSize: "24px" }}>🏟️</span>
          </div>
          <div>
            <h1 style={{ fontSize: "2.25rem", fontWeight: "800", letterSpacing: "-0.02em", margin: 0, color: "var(--text-primary)" }}>
              CrowdShield <span style={{ color: "var(--google-blue)" }}>AI</span>
            </h1>
            <p style={{ color: "var(--text-secondary)", margin: 0, fontSize: "1rem", marginTop: "4px" }}>
              Multi-Agent Stadium Command Platform
            </p>
          </div>
        </div>
        <div style={{ display: "flex", gap: "24px", alignItems: "center" }}>
          <SimulatorControls />
          <EmergencyPanel />
        </div>
      </header>

      {/* Main Content Grid */}
      <div style={{ display: "grid", gridTemplateColumns: "1.2fr 1fr", gap: "32px" }}>
        
        {/* Left Column: Heatmap and Gate Status */}
        <div style={{ display: "flex", flexDirection: "column", gap: "32px" }}>
          {/* Heatmap gets primary focus */}
          <div className="glass-panel" style={{ height: "550px", position: "relative" }}>
             <h3 style={{ fontSize: "1.2rem", fontWeight: "700", marginBottom: "20px", display: "flex", alignItems: "center", gap: "8px" }}>
               <span style={{ color: "var(--google-green)" }}>●</span> Live Cricket Stadium Twin
             </h3>
            <StadiumHeatmap />
          </div>
          <div className="glass-panel">
            <h3 style={{ fontSize: "1.2rem", fontWeight: "700", marginBottom: "20px" }}>Gate Throughput</h3>
            <GateStatus />
          </div>
        </div>

        {/* Right Column: Weather, Capacity, AI Feed */}
        <div style={{ display: "flex", flexDirection: "column", gap: "32px" }}>
          <div style={{ display: "flex", gap: "24px" }}>
            <div className="glass-panel" style={{ flex: 1 }}>
              <WeatherWidget />
            </div>
            <div className="glass-panel" style={{ flex: 1, display: 'flex', justifyContent: 'center', alignItems: 'center' }}>
              <CapacityGauge />
            </div>
          </div>
          
          <div className="glass-panel" style={{ flex: 1, display: "flex", flexDirection: "column" }}>
            <h3 style={{ fontSize: "1.2rem", fontWeight: "700", marginBottom: "20px", display: "flex", alignItems: "center", gap: "8px" }}>
              <span style={{ color: "var(--google-blue)" }}>❖</span> Live Agent Activity
            </h3>
            <div style={{ height: "250px", marginBottom: "20px" }}>
              <AgentFeed />
            </div>
            
            <h3 style={{ fontSize: "1.2rem", fontWeight: "700", marginBottom: "20px", display: "flex", alignItems: "center", gap: "8px" }}>
              <span style={{ color: "var(--google-green)" }}>⌘</span> Orchestrator Command
            </h3>
            <div style={{ flex: 1 }}>
              <ChatCommand />
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
