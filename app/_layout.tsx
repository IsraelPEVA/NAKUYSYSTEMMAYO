import { Tabs } from 'expo-router';

import { useGlobalStore } from './store/useGlobalStore';
import { useEffect, useState } from 'react';

// SplashScreen from expo-splash-screen handled by Expo SDK


// NativeWind configurado via env.d.ts


export default function RootLayout() {
  const { pantalla } = useGlobalStore();
  const [isReady, setIsReady] = useState(false);

  useEffect(() => {
    async function prepare() {
      await new Promise(resolve => setTimeout(() => resolve(undefined), 2000)); // Splash time
      useGlobalStore.getState().setPantalla('dashboard');
      try {
        // Mantener splash hasta store listo
        if (pantalla !== 'splash') {
          // Splash auto
        }


      } catch (e) {
        console.warn(e);
      } finally {
        setIsReady(true);
      }
    }

    prepare();
  }, [pantalla]);

  if (!isReady) return null;

return <Tabs screenOptions={{ headerShown: false }} />;
}
