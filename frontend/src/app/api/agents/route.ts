import { NextResponse } from 'next/server';

export async function POST(request: Request) {
  try {
    const { command } = await request.json();
    
    // Call the FastAPI backend orchestrator
    const res = await fetch('http://127.0.0.1:8000/api/agents/command', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': 'Bearer mock_admin_token'
      },
      body: JSON.stringify({ command })
    });
    
    if (!res.ok) {
      throw new Error(`Backend error: ${res.statusText}`);
    }
    
    const data = await res.json();
    return NextResponse.json(data);
  } catch (error: any) {
    console.error("Agent API error:", error);
    return NextResponse.json({ status: "error", message: error.message }, { status: 500 });
  }
}
