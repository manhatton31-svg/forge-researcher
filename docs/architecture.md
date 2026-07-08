# Architecture

## Overview

ForgeResearcher is the **intelligence and data layer** in the ForgeResonance agent stack. It researches topics and delivers structured outputs for the Economist and Orchestrator.

## Stack Position

```
ForgeResearcher (Stage 1: Research)
        │
        ▼ prior_stages / grounding_citations
Stigmergic Exponential Economist (Stage 2: Analysis)
        │
        ▼ creation_sequence
ForgeResonance Orchestrator (coordinates)
        │
        ▼ build request
ForgeBuilder (Stage 3: Implementation)
```

## Components

```
agent.py
├── Chat Protocol (human research)
├── ForgeResearchProtocol (agent research + economist support)
└── ForgeResearcherFeedbackProtocol (learning)
         │
         ▼
   ResearchEngine
         │
    ┌────┼────┐
    │    │    │
 general tech market
researcher researcher researcher
```

## Phased Implementation

| Phase | Status | Components |
|-------|--------|------------|
| Phase 1 | Complete | Core research, dual-mode, source grounding, learning loop |
| Phase 2 | Complete | Economist support protocol, domain modules, stack integration |
| Phase 3 | Complete | Research evolution proposals, preference learning |