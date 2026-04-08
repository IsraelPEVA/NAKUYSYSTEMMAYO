import { Slot, Stack } from 'expo-router';
import { useGlobalStore } from '../store/useGlobalStore';
import { useEffect } from 'react';

export default function RootLayout() {
  const fetchNivel = useGlobalStore((state) => state.fetchNivel);

  useEffect(() => {
    const interval = setInterval(fetchNivel, 3000);
    return () => clearInterval(interval);
  }, []);

  return (
    <Stack screenOptions={{ headerShown: false, contentStyle: { backgroundColor: '#0d0d0d' } }}>
      <Slot />
    </Stack>
  );
}
