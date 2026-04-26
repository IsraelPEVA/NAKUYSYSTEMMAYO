import { View, Text, TouchableOpacity, Image } from 'react-native';
import { useRouter } from 'expo-router';
import { useGlobalStore } from '../../store/useGlobalStore';
import { useEffect } from 'react';

export default function SplashScreen() {
  const router = useRouter();

  return (
    <View className="flex-1 bg-[#0d0d0d] justify-center items-center">
      <View className="mb-6">
        <Image 
          source={require('../../assets/logo.png')} 
          style={{ width: 150, height: 150 }}
          resizeMode="contain"
        />
      </View>
      <Text className="text-4xl font-bold text-[#00e5ff] mb-4">NakuySystem</Text>
      <Text className="text-xl text-white mb-12">Sistema inteligente de monitoreo de agua</Text>
      
      <TouchableOpacity 
        onPress={() => router.replace('/bienvenida')}
        className="bg-[#00e5ff] px-10 py-4 rounded-full shadow-[0_6px_30px_rgba(0,229,255,0.6)] flex-row items-center"
      >
        <Text className="text-[#0d0d0d] font-bold text-lg mr-2">💧 Entrar</Text>
      </TouchableOpacity>
    </View>
  );
}
