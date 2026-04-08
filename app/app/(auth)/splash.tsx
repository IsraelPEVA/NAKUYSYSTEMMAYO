import { View, Text } from 'react-native';
import { useRouter } from 'expo-router';
import { useGlobalStore } from '../../store/useGlobalStore';
import { useEffect } from 'react';

export default function SplashScreen() {
  const router = useRouter();
  const setUsuario = useGlobalStore((state) => state.setUsuario);

  useEffect(() => {
      const timer = setTimeout(() => {
        // Check if user logged (simulado por ahora)
        const user = 'aram1905'; 
        if (user) {
          setUsuario(user);
          router.replace('/prototipo');
        } else {
          router.replace('/login');
        }
      }, 2000);
    return () => clearTimeout(timer);
  }, []);

  return (
    <View className="flex-1 bg-[#0d0d0d] justify-center items-center">
      <Text className="text-4xl font-bold text-[#00e5ff] mb-4">NakuySystem</Text>
      <Text className="text-xl text-white">Cargando...</Text>
    </View>
  );
}
