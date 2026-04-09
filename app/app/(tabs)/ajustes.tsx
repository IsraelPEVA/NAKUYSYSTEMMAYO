import { View, Text, TouchableOpacity, ScrollView, Switch } from 'react-native';
import { useRouter } from 'expo-router';
import { useGlobalStore } from '../../store/useGlobalStore';
import AsyncStorage from '@react-native-async-storage/async-storage';
import { PROTOTYPES } from '../../constants';
import { useState } from 'react';

export default function AjustesScreen() {
  const { 
    valvula, toggleValvula, prototipo, setPrototipo, modo_real, puede,
    usuario, pushNotif 
  } = useGlobalStore();
  const router = useRouter();
  const [modoDemo, setModoDemo] = useState(!modo_real);

  const logout = async () => {
    await AsyncStorage.removeItem('user');
    router.replace('/login');
  };

  return (
    <ScrollView className="flex-1 bg-[#0d0d0d] p-4">
      <Text className="text-white text-2xl font-bold mb-6">Ajustes</Text>

      <View className="bg-[#1a1a1a] p-4 rounded-lg mb-4">
        <Text className="text-white font-bold mb-2">Usuario: {usuario}</Text>
        <Text className="text-gray-400 mb-4">
          Prototipo: {PROTOTYPES[prototipo as keyof typeof PROTOTYPES] ? prototipo : 'Nakuy Core'} {PROTOTYPES[prototipo as keyof typeof PROTOTYPES]?.emoji || '💧'}
        </Text>
        
        {puede('cerrar_suministro') && (
          <TouchableOpacity 
            className={`p-3 rounded-lg mb-4 ${valvula ? 'bg-green-600' : 'bg-red-600'}`}
            onPress={toggleValvula}
            disabled={!puede('cerrar_suministro')}
          >
            <Text className="text-white font-bold text-center">
              Válvula: {valvula ? 'ABIERTA' : 'CERRADA'}
            </Text>
          </TouchableOpacity>
        )}

        <View className="flex-row items-center justify-between">
          <Text className="text-white">Modo Demo</Text>
          <Switch 
            value={modoDemo} 
            onValueChange={(v) => {
              setModoDemo(v);
              useGlobalStore.getState().setModoReal(!v);
            }} 
          />
        </View>
      </View>

      <TouchableOpacity 
        className="bg-red-600 p-4 rounded-lg"
        onPress={logout}
      >
        <Text className="text-white font-bold text-center">Cerrar Sesión</Text>
      </TouchableOpacity>

      <TouchableOpacity 
        className="bg-[#00e5ff] p-3 mt-4 rounded-lg"
        onPress={() => pushNotif('Test', 'Desde ajustes', 'info')}
      >
        <Text className="text-black font-bold text-center">Test Notif</Text>
      </TouchableOpacity>
    </ScrollView>
  );
}

