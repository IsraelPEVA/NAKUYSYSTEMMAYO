import { Slot, Stack } from 'expo-router';
import { useGlobalStore } from '../store/useGlobalStore';
import { useEffect } from 'react';

export default function RootLayout() {
  const { modo_real, fetchNivel } = useGlobalStore();

  useEffect(() => {
    if (modo_real) {
      const interval = setInterval(fetchNivel, 3000);
      return () => clearInterval(interval);
    }
  }, [modo_real, fetchNivel]);

  return (
    <Stack screenOptions={{ headerShown: false, contentStyle: { backgroundColor: '#0d0d0d' } }}>
      <Slot />
    </Stack>
  );
}
