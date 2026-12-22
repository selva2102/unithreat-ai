import React, { useState } from 'react';
import { useUniThreat } from './hooks/useUniThreat';
import { Header } from './components/Header';
import { Sidebar } from './components/Sidebar';
import { AlertDrawer } from './components/AlertDrawer';
import { ExportModal } from './components/ExportModal';

import { OverviewPage } from './pages/OverviewPage';
import { AlertsPage } from './pages/AlertsPage';
import { TrafficAnalyticsPage } from './pages/TrafficAnalyticsPage';
import { ThreatAnalyticsPage } from './pages/ThreatAnalyticsPage';
import { DnsIntelligencePage } from './pages/DnsIntelligencePage';
import { EncryptedTrafficPage } from './pages/EncryptedTrafficPage';
import { ReconnaissancePage } from './pages/ReconnaissancePage';
import { ExfiltrationPage } from './pages/ExfiltrationPage';
import { NetworkMapPage } from './pages/NetworkMapPage';
import { AiModelsPage } from './pages/AiModelsPage';
import { DatasetPage } from './pages/DatasetPage';
import { ReplayCenterPage } from './pages/ReplayCenterPage';
import { BenchmarkPage } from './pages/BenchmarkPage';
import { ArchitecturePage } from './pages/ArchitecturePage';
import { SettingsPage } from './pages/SettingsPage';

export function App() {
  const [currentPage, setCurrentPage] = useState('overview');
  const [isExportOpen, setIsExportOpen] = useState(false);

  const {
    metrics,
    alerts,
    recentFlows,
    demoStatus,
    isConnected,
    selectedAlert,
    setSelectedAlert,
  } = useUniThreat();

  const renderCurrentPage = () => {
    switch (currentPage) {
      case 'overview':
        return (
          <OverviewPage
            metrics={metrics}
            alerts={alerts}
            recentFlows={recentFlows}
            onSelectAlert={setSelectedAlert}
            onNavigate={setCurrentPage}
          />
        );
      case 'alerts':
        return <AlertsPage alerts={alerts} onSelectAlert={setSelectedAlert} />;
      case 'traffic':
        return <TrafficAnalyticsPage />;
      case 'threats':
        return <ThreatAnalyticsPage />;
      case 'dns':
        return <DnsIntelligencePage alerts={alerts} />;
      case 'encrypted':
        return <EncryptedTrafficPage alerts={alerts} />;
      case 'recon':
        return <ReconnaissancePage alerts={alerts} flows={recentFlows} />;
      case 'exfiltration':
        return <ExfiltrationPage alerts={alerts} flows={recentFlows} />;
      case 'network':
        return <NetworkMapPage alerts={alerts} flows={recentFlows} />;
      case 'models':
        return <AiModelsPage />;
      case 'dataset':
        return <DatasetPage />;
      case 'replay':
        return <ReplayCenterPage />;
      case 'benchmark':
        return <BenchmarkPage />;
      case 'architecture':
        return <ArchitecturePage />;
      case 'settings':
        return <SettingsPage />;
      default:
        return (
          <OverviewPage
            metrics={metrics}
            alerts={alerts}
            recentFlows={recentFlows}
            onSelectAlert={setSelectedAlert}
            onNavigate={setCurrentPage}
          />
        );
    }
  };

  return (
    <div className="min-h-screen bg-[#080d1a] text-slate-100 flex flex-col font-sans">
      <Header
        metrics={metrics}
        demoStatus={demoStatus}
        isConnected={isConnected}
        onOpenExport={() => setIsExportOpen(true)}
        onNavigate={setCurrentPage}
      />

      <div className="flex flex-1 overflow-hidden">
        <Sidebar
          currentPage={currentPage}
          onSelectPage={setCurrentPage}
          alertCount={alerts.length}
        />
        <main className="flex-1 overflow-y-auto bg-[#080d1a]">
          {renderCurrentPage()}
        </main>
      </div>

      <AlertDrawer alert={selectedAlert} onClose={() => setSelectedAlert(null)} />
      <ExportModal isOpen={isExportOpen} onClose={() => setIsExportOpen(false)} />
    </div>
  );
}

export default App;
