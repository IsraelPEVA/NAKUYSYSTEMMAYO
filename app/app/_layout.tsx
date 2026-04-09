import { Stack } from 'expo-router';
import { useGlobalStore } from '../store/useGlobalStore';
import { useEffect, useState } from 'react';
import { View, ActivityIndicator } from 'react-native';
import { SafeAreaProvider } from 'react-native-safe-area-context';
import { PushBanner } from '../components/PushBanner';
import '../global.css';

export default function RootLayout() {
  const { modo_real, fetchNivel, conectado } = useGlobalStore();
  const [isReady, setIsReady] = useState(false);

  useEffect(() => {
    // Initial setup
    const init = async () => {
      // Simulate splash/loading if needed
      await new Promise(resolve => setTimeout(resolve, 500));
      setIsReady(true);
    };
    init();
  }, []);

  useEffect(() => {
    // Polling logic: Runs every 3s if we want real-time data or simulation
    // We remove the 'conectado' check to allow the system to try to reconnect 
    const interval = setInterval(fetchNivel, 3000);
    return () => clearInterval(interval);
  }, [fetchNivel]);

  if (!isReady) {
    return (
      <View style={{ flex: 1, backgroundColor: '#0d0d0d', justifyContent: 'center', alignItems: 'center' }}>
        <ActivityIndicator size="large" color="#00e5ff" />
      </View>
    );
  }

  return (
    <SafeAreaProvider>
      <View style={{ flex: 1 }}>
        <Stack screenOptions={{ 
          headerShown: false, 
          contentStyle: { backgroundColor: '#0d0d0d' },
          animation: 'fade'
        }}>
          <Stack.Screen name="(auth)" />
          <Stack.Screen name="index" />
          <Stack.Screen name="prototipo" />
          <Stack.Screen name="(tabs)" />
        </Stack>
        <PushBanner />
      </View>
    </SafeAreaProvider>
  );
}
